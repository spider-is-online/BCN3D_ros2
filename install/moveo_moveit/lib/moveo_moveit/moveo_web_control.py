#!/usr/bin/env python3

import json
import threading
from functools import partial
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List
from xml.etree import ElementTree

from ament_index_python.packages import get_package_share_directory
from builtin_interfaces.msg import Duration
from control_msgs.action import FollowJointTrajectory
from geometry_msgs.msg import PoseStamped
from moveit_msgs.msg import RobotState
from moveit_msgs.srv import GetPositionIK
import rclpy
from rclpy.action import ActionClient
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import JointState
from tf2_ros import Buffer, TransformException, TransformListener
from tf_transformations import euler_from_quaternion, quaternion_from_euler
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint


class MoveoWebControl(Node):
    ARM_JOINTS = ["Joint_1", "Joint_2", "Joint_3", "Joint_4", "Joint_5"]
    HOME_NAME = "Home"
    DEFAULT_ARM_POSITIONS = {
        "Joint_1": 0.0,
        "Joint_2": 0.6386,
        "Joint_3": 0.5523,
        "Joint_4": -0.4143,
        "Joint_5": 0.9148,
    }

    def __init__(self) -> None:
        super().__init__("moveo_web_control")

        self.declare_parameter("host", "0.0.0.0")
        self.declare_parameter("port", 8080)
        self.declare_parameter("planning_group", "arm")
        self.declare_parameter("base_frame", "base_link")
        self.declare_parameter("ee_link", "Link_5")
        self.declare_parameter("trajectory_action", "/arm_controller/follow_joint_trajectory")
        self.declare_parameter("ik_service", "/compute_ik")
        self.declare_parameter("default_motion_time", 2.0)

        self.host = str(self.get_parameter("host").value)
        self.port = int(self.get_parameter("port").value)
        self.planning_group = str(self.get_parameter("planning_group").value)
        self.base_frame = str(self.get_parameter("base_frame").value)
        self.ee_link = str(self.get_parameter("ee_link").value)
        self.default_motion_time = float(self.get_parameter("default_motion_time").value)

        callback_group = ReentrantCallbackGroup()
        self._command_lock = threading.Lock()
        self._state_lock = threading.Lock()
        self._status_lock = threading.Lock()

        self._joint_positions: Dict[str, float] = dict(self.DEFAULT_ARM_POSITIONS)
        self._last_status = {"level": "info", "message": "Moveo web control is ready."}
        self._joint_limits = self._load_joint_limits()
        self._web_dir = Path(get_package_share_directory("moveo_moveit")) / "web"

        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self, spin_thread=False)
        self._joint_state_sub = self.create_subscription(
            JointState,
            "/joint_states",
            self._joint_state_cb,
            20,
            callback_group=callback_group,
        )
        self._ik_client = self.create_client(
            GetPositionIK,
            str(self.get_parameter("ik_service").value),
            callback_group=callback_group,
        )
        self._trajectory_client = ActionClient(
            self,
            FollowJointTrajectory,
            str(self.get_parameter("trajectory_action").value),
            callback_group=callback_group,
        )

    @property
    def web_dir(self) -> Path:
        return self._web_dir

    def _load_joint_limits(self) -> Dict[str, Dict[str, float]]:
        urdf_path = Path(get_package_share_directory("moveo_urdf")) / "urdf" / "moveo_urdf.urdf"
        tree = ElementTree.parse(urdf_path)
        limits: Dict[str, Dict[str, float]] = {}
        for joint in tree.getroot().findall("joint"):
            name = joint.attrib.get("name", "")
            if name not in self.ARM_JOINTS:
                continue
            limit = joint.find("limit")
            if limit is None:
                continue
            limits[name] = {
                "lower": float(limit.attrib.get("lower", "-1.5707")),
                "upper": float(limit.attrib.get("upper", "1.5707")),
                "velocity": float(limit.attrib.get("velocity", "1.0")),
            }
        if len(limits) != len(self.ARM_JOINTS):
            self.get_logger().warning("Falling back to default arm limits for web UI sliders.")
            return {
                name: {"lower": -1.5707, "upper": 1.5707, "velocity": 1.0}
                for name in self.ARM_JOINTS
            }
        return limits

    def _joint_state_cb(self, msg: JointState) -> None:
        with self._state_lock:
            for name, position in zip(msg.name, msg.position):
                if name in self.ARM_JOINTS:
                    self._joint_positions[name] = float(position)

    def _set_status(self, level: str, message: str) -> None:
        with self._status_lock:
            self._last_status = {"level": level, "message": message}

    def _get_status(self) -> Dict[str, str]:
        with self._status_lock:
            return dict(self._last_status)

    def _get_current_joint_positions(self) -> List[float]:
        with self._state_lock:
            return [self._joint_positions.get(name, self.DEFAULT_ARM_POSITIONS[name]) for name in self.ARM_JOINTS]

    def _get_home_joint_positions(self) -> List[float]:
        return [self.DEFAULT_ARM_POSITIONS[name] for name in self.ARM_JOINTS]

    def _duration_msg(self, seconds: float) -> Duration:
        whole = int(seconds)
        nanos = int((seconds - whole) * 1_000_000_000)
        return Duration(sec=whole, nanosec=nanos)

    def _wait_for_future(self, future, timeout_sec: float):
        done = threading.Event()
        future.add_done_callback(lambda _: done.set())
        if not done.wait(timeout_sec):
            raise TimeoutError(f"Timed out after {timeout_sec:.1f} seconds.")
        return future.result()

    def _lookup_pose(self) -> Dict[str, float]:
        transform = self._tf_buffer.lookup_transform(self.base_frame, self.ee_link, Time())
        translation = transform.transform.translation
        rotation = transform.transform.rotation
        roll, pitch, yaw = euler_from_quaternion([rotation.x, rotation.y, rotation.z, rotation.w])
        return {
            "x": translation.x,
            "y": translation.y,
            "z": translation.z,
            "qx": rotation.x,
            "qy": rotation.y,
            "qz": rotation.z,
            "qw": rotation.w,
            "roll": roll,
            "pitch": pitch,
            "yaw": yaw,
        }

    def get_state(self) -> Dict[str, Any]:
        pose = None
        try:
            pose = self._lookup_pose()
        except TransformException:
            pose = None

        ordered_positions = self._get_current_joint_positions()
        return {
            "arm_joints": self.ARM_JOINTS,
            "home_name": self.HOME_NAME,
            "home_positions_ordered": self._get_home_joint_positions(),
            "joint_limits": self._joint_limits,
            "joint_positions": dict(zip(self.ARM_JOINTS, ordered_positions)),
            "joint_positions_ordered": ordered_positions,
            "pose": pose,
            "status": self._get_status(),
            "services": {
                "ik_ready": self._ik_client.service_is_ready(),
                "trajectory_ready": self._trajectory_client.server_is_ready(),
            },
        }

    def _validate_joint_targets(self, positions: List[float]) -> None:
        if len(positions) != len(self.ARM_JOINTS):
            raise ValueError(f"Expected {len(self.ARM_JOINTS)} joint values.")
        for name, position in zip(self.ARM_JOINTS, positions):
            limits = self._joint_limits[name]
            if position < limits["lower"] or position > limits["upper"]:
                raise ValueError(
                    f"{name} target {position:.3f} rad is outside [{limits['lower']:.3f}, {limits['upper']:.3f}]."
                )

    def execute_joint_move(self, positions: List[float], motion_time: float | None = None) -> Dict[str, Any]:
        motion_time = float(motion_time or self.default_motion_time)
        self._validate_joint_targets(positions)

        with self._command_lock:
            if not self._trajectory_client.wait_for_server(timeout_sec=3.0):
                raise RuntimeError("Arm controller action server is not ready.")

            trajectory = JointTrajectory()
            trajectory.joint_names = list(self.ARM_JOINTS)
            point = JointTrajectoryPoint()
            point.positions = [float(value) for value in positions]
            point.velocities = [0.0] * len(self.ARM_JOINTS)
            point.accelerations = [0.0] * len(self.ARM_JOINTS)
            point.time_from_start = self._duration_msg(max(0.5, motion_time))
            trajectory.points = [point]

            goal_msg = FollowJointTrajectory.Goal()
            goal_msg.trajectory = trajectory
            goal_msg.goal_time_tolerance = self._duration_msg(max(0.5, motion_time * 0.5))

            goal_handle = self._wait_for_future(
                self._trajectory_client.send_goal_async(goal_msg),
                timeout_sec=motion_time + 5.0,
            )
            if not goal_handle.accepted:
                raise RuntimeError("Joint trajectory goal was rejected.")

            result = self._wait_for_future(
                goal_handle.get_result_async(),
                timeout_sec=motion_time + 10.0,
            )

        error_code = int(result.result.error_code)
        if error_code != FollowJointTrajectory.Result.SUCCESSFUL:
            error_text = result.result.error_string or f"Controller returned error code {error_code}."
            raise RuntimeError(error_text)

        message = "Joint motion executed successfully."
        self._set_status("success", message)
        return {"ok": True, "message": message, "target_positions": positions}

    def execute_home(self, motion_time: float | None = None) -> Dict[str, Any]:
        result = self.execute_joint_move(self._get_home_joint_positions(), motion_time)
        result["message"] = "Robot returned to Home."
        result["home_name"] = self.HOME_NAME
        self._set_status("success", result["message"])
        return result

    def execute_cartesian_move(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        motion_time = float(payload.get("motion_time", self.default_motion_time))
        avoid_collisions = bool(payload.get("avoid_collisions", True))

        current_pose = self._lookup_pose()
        x = float(payload["x"])
        y = float(payload["y"])
        z = float(payload["z"])

        use_current_orientation = bool(payload.get("use_current_orientation", True))
        if use_current_orientation:
            quaternion = [
                current_pose["qx"],
                current_pose["qy"],
                current_pose["qz"],
                current_pose["qw"],
            ]
        else:
            roll = float(payload.get("roll", current_pose["roll"]))
            pitch = float(payload.get("pitch", current_pose["pitch"]))
            yaw = float(payload.get("yaw", current_pose["yaw"]))
            quaternion = quaternion_from_euler(roll, pitch, yaw)

        request = GetPositionIK.Request()
        request.ik_request.group_name = self.planning_group
        request.ik_request.ik_link_name = self.ee_link
        request.ik_request.pose_stamped = PoseStamped()
        request.ik_request.pose_stamped.header.frame_id = self.base_frame
        request.ik_request.pose_stamped.header.stamp = self.get_clock().now().to_msg()
        request.ik_request.pose_stamped.pose.position.x = x
        request.ik_request.pose_stamped.pose.position.y = y
        request.ik_request.pose_stamped.pose.position.z = z
        request.ik_request.pose_stamped.pose.orientation.x = quaternion[0]
        request.ik_request.pose_stamped.pose.orientation.y = quaternion[1]
        request.ik_request.pose_stamped.pose.orientation.z = quaternion[2]
        request.ik_request.pose_stamped.pose.orientation.w = quaternion[3]
        request.ik_request.avoid_collisions = avoid_collisions
        request.ik_request.timeout = self._duration_msg(0.5)

        robot_state = RobotState()
        robot_state.joint_state.name = list(self.ARM_JOINTS)
        robot_state.joint_state.position = self._get_current_joint_positions()
        request.ik_request.robot_state = robot_state

        with self._command_lock:
            if not self._ik_client.wait_for_service(timeout_sec=3.0):
                raise RuntimeError("MoveIt IK service is not ready.")
            response = self._wait_for_future(
                self._ik_client.call_async(request),
                timeout_sec=5.0,
            )

        if response.error_code.val != 1:
            raise RuntimeError(f"IK failed with MoveIt error code {response.error_code.val}.")

        solution_lookup = dict(zip(response.solution.joint_state.name, response.solution.joint_state.position))
        target_positions = [float(solution_lookup[name]) for name in self.ARM_JOINTS]
        result = self.execute_joint_move(target_positions, motion_time)
        result["pose_target"] = {
            "x": x,
            "y": y,
            "z": z,
            "use_current_orientation": use_current_orientation,
            "avoid_collisions": avoid_collisions,
        }
        self._set_status("success", "Cartesian target executed successfully.")
        return result


class MoveoRequestHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, controller: MoveoWebControl, assets_dir: Path, **kwargs) -> None:
        self.controller = controller
        self.assets_dir = assets_dir
        super().__init__(*args, **kwargs)

    def log_message(self, format: str, *args) -> None:
        self.controller.get_logger().info("webui: " + (format % args))

    def _send_json(self, payload: Dict[str, Any], status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str) -> None:
        if not path.exists():
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        data = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self) -> Dict[str, Any]:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError as exc:
            raise ValueError("Invalid Content-Length header.") from exc
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            self._send_file(self.assets_dir / "index.html", "text/html; charset=utf-8")
            return
        if self.path == "/app.css":
            self._send_file(self.assets_dir / "app.css", "text/css; charset=utf-8")
            return
        if self.path == "/app.js":
            self._send_file(self.assets_dir / "app.js", "application/javascript; charset=utf-8")
            return
        if self.path == "/api/state":
            self._send_json(self.controller.get_state())
            return
        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        try:
            payload = self._read_json()
            if self.path == "/api/joints":
                positions = payload.get("positions")
                if not isinstance(positions, list):
                    raise ValueError("`positions` must be a list of joint values.")
                result = self.controller.execute_joint_move(
                    [float(value) for value in positions],
                    payload.get("motion_time"),
                )
                self._send_json(result)
                return
            if self.path == "/api/cartesian":
                result = self.controller.execute_cartesian_move(payload)
                self._send_json(result)
                return
            if self.path == "/api/home":
                result = self.controller.execute_home(payload.get("motion_time"))
                self._send_json(result)
                return
            self.send_error(HTTPStatus.NOT_FOUND)
        except TimeoutError as exc:
            self.controller._set_status("error", str(exc))
            self._send_json({"ok": False, "message": str(exc)}, status=HTTPStatus.GATEWAY_TIMEOUT)
        except (KeyError, ValueError, RuntimeError, TransformException) as exc:
            self.controller._set_status("error", str(exc))
            self._send_json({"ok": False, "message": str(exc)}, status=HTTPStatus.BAD_REQUEST)
        except Exception as exc:  # pragma: no cover - defensive path for live control
            self.controller._set_status("error", f"Unexpected error: {exc}")
            self._send_json(
                {"ok": False, "message": f"Unexpected error: {exc}"},
                status=HTTPStatus.INTERNAL_SERVER_ERROR,
            )


def main() -> None:
    rclpy.init()
    node = MoveoWebControl()
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()

    server = ThreadingHTTPServer(
        (node.host, node.port),
        partial(MoveoRequestHandler, controller=node, assets_dir=node.web_dir),
    )
    node.get_logger().info(f"Moveo web UI available at http://127.0.0.1:{node.port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        executor.shutdown()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
        spin_thread.join(timeout=2.0)


if __name__ == "__main__":
    main()
