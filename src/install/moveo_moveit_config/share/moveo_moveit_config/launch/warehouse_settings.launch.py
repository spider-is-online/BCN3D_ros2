from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("moveit_warehouse_host", default_value="localhost"),
        DeclareLaunchArgument("moveit_warehouse_port", default_value="33829"),
    ])
