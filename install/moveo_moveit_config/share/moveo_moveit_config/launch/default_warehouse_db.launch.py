from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("reset", default_value="false"),
        DeclareLaunchArgument("moveit_warehouse_database_path", default_value=""),
    ])
