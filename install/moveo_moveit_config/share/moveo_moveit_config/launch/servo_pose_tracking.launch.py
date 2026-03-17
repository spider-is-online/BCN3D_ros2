import os
import sys
import yaml

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

sys.path.append(os.path.dirname(__file__))
from moveit_config import get_moveit_config


def load_yaml(package_name, relative_path):
    package_path = get_package_share_directory(package_name)
    with open(os.path.join(package_path, relative_path), "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def generate_launch_description():
    moveit_config = get_moveit_config()
    use_rviz = LaunchConfiguration("use_rviz")
    use_sim_time = LaunchConfiguration("use_sim_time")

    servo_config = load_yaml("moveo_moveit_config", "config/pose_tracking_settings.yaml")
    servo_config.update(load_yaml("moveo_moveit_config", "config/servo_pose_tracking.yaml"))
    servo_params = {"moveit_servo": servo_config}

    ros2_controllers = PathJoinSubstitution(
        [FindPackageShare("moveo_moveit_config"), "config", "ros2_controllers.yaml"]
    )

    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=[
            "-d",
            PathJoinSubstitution(
                [FindPackageShare("moveo_moveit_config"), "launch", "servo_pose_tracking.rviz"]
            ),
        ],
        parameters=[moveit_config.to_dict()],
        condition=IfCondition(use_rviz),
        output="screen",
    )

    static_tf = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        arguments=["--frame-id", "odom", "--child-frame-id", "base_link"],
        output="screen",
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[
            moveit_config.robot_description,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
        output="screen",
    )

    ros2_control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[
            moveit_config.robot_description,
            ros2_controllers,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
        output="screen",
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager",
            "--controller-manager-timeout",
            "300",
        ],
        output="screen",
    )

    arm_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["arm_controller", "--controller-manager", "/controller_manager"],
        output="screen",
    )

    gripper_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["gripper_controller", "--controller-manager", "/controller_manager"],
        output="screen",
    )

    servo_pose_tracking = Node(
        package="moveit_servo",
        executable="servo_pose_tracking_demo",
        parameters=[
            moveit_config.to_dict(),
            servo_params,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
        output="screen",
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument("use_rviz", default_value="true"),
            DeclareLaunchArgument("use_sim_time", default_value="false"),
            static_tf,
            robot_state_publisher,
            ros2_control_node,
            joint_state_broadcaster_spawner,
            arm_controller_spawner,
            gripper_controller_spawner,
            servo_pose_tracking,
            rviz,
        ]
    )
