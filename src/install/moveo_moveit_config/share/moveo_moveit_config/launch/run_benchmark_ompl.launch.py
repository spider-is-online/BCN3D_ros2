import os
import sys

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

sys.path.append(os.path.dirname(__file__))
from moveit_config import get_moveit_config


def generate_launch_description():
    moveit_config = get_moveit_config()

    benchmark_node = Node(
        package="moveit_ros_benchmarks",
        executable="moveit_run_benchmark",
        output="screen",
        arguments=[LaunchConfiguration("cfg"), "--benchmark-planners"],
        parameters=[
            moveit_config.to_dict(),
        ],
    )

    return LaunchDescription([
        DeclareLaunchArgument("cfg"),
        benchmark_node,
    ])
