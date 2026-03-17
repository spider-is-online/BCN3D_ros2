#!/usr/bin/env python3

import time

from espeak import espeak
from moveo_moveit.msg import ArmJointState
import rclpy
from rclpy.node import Node
import zmq


GRIPPER = {"open": 0, "banana": 70, "apple": 50}
UPRIGHT = [0, 0, 0, 0, 0, 0]

APPLE_PICK = [0, -2243, -23410, 14, -800, GRIPPER["apple"]]
APPLE_MOVE = [0, -1113, -17410, 14, -3300, GRIPPER["apple"]]
APPLE_PLACE = [-4600, -2400, -18410, 91, -800, GRIPPER["open"]]

BANANA_PICK = [0, -2243, -24410, 14, -400, GRIPPER["banana"]]
BANANA_MOVE = [0, -1043, -17410, 14, -3300, GRIPPER["banana"]]
BANANA_PLACE = [4600, -2400, -20410, -91, -400, GRIPPER["open"]]

OBJECT_TRAJECTORIES = {
    "apple": [UPRIGHT, APPLE_PICK, APPLE_MOVE, APPLE_PLACE, UPRIGHT],
    "banana": [UPRIGHT, BANANA_PICK, BANANA_MOVE, BANANA_PLACE, UPRIGHT],
}


class MoveoObjectRecognitionPublisher(Node):
    def __init__(self) -> None:
        super().__init__("pick_and_place_object_detection")
        self.publisher = self.create_publisher(ArmJointState, "joint_steps", 10)
        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.SUB)
        self.socket.connect("tcp://127.0.0.1:5556")
        self.socket.setsockopt_string(zmq.SUBSCRIBE, "detected_object")

    def subscribe_detected_object(self) -> str:
        self.get_logger().info("Waiting for detected objects...")
        detected_object = self.socket.recv_string()
        parts = detected_object.split()
        if len(parts) == 3:
          return parts[1]
        if len(parts) == 4:
          return parts[1] + " " + parts[2]
        return ""

    def publish_detected_object(self) -> None:
        while rclpy.ok():
            label = self.subscribe_detected_object()
            if not label:
                continue

            self.get_logger().info(f"Detected object: {label}")
            if label in OBJECT_TRAJECTORIES:
                for joint_values in OBJECT_TRAJECTORIES[label]:
                    goal = ArmJointState()
                    goal.position1 = joint_values[0]
                    goal.position2 = joint_values[1]
                    goal.position3 = joint_values[2]
                    goal.position4 = joint_values[3]
                    goal.position5 = joint_values[4]
                    goal.position6 = joint_values[5]
                    self.publisher.publish(goal)
                    time.sleep(10.0)

            espeak.synth(label)
            while espeak.is_playing():
                time.sleep(0.1)


def main() -> None:
    rclpy.init()
    node = MoveoObjectRecognitionPublisher()
    try:
        node.publish_detected_object()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
