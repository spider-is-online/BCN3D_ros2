from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="moveit_setup_assistant",
            executable="moveit_setup_assistant",
            output="screen",
            arguments=[["--config_pkg=", FindPackageShare("moveo_moveit_config")]],
        ),
    ])
