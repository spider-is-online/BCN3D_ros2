from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    joy_node = Node(
        package="joy",
        executable="joy_node",
        name="joy",
        output="screen",
        parameters=[{
            "dev": LaunchConfiguration("dev"),
            "deadzone": 0.2,
            "autorepeat_rate": 40.0,
            "coalesce_interval": 0.025,
        }],
    )

    return LaunchDescription([
        DeclareLaunchArgument("dev", default_value="/dev/input/js0"),
        joy_node,
    ])
