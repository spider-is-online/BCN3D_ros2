import os
import sys

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

sys.path.append(os.path.dirname(__file__))
from moveit_config import get_moveit_config


def generate_launch_description():
    moveit_config = get_moveit_config()
    should_publish = ParameterValue(LaunchConfiguration("publish_monitored_planning_scene"), value_type=bool)

    move_group_configuration = {
        "allow_trajectory_execution": ParameterValue(
            LaunchConfiguration("allow_trajectory_execution"),
            value_type=bool,
        ),
        "capabilities": "",
        "disable_capabilities": "",
        "monitor_dynamics": False,
        "publish_robot_description": True,
        "publish_robot_description_semantic": True,
        "publish_planning_scene": should_publish,
        "publish_geometry_updates": should_publish,
        "publish_state_updates": should_publish,
        "publish_transforms_updates": should_publish,
        "use_sim_time": ParameterValue(LaunchConfiguration("use_sim_time"), value_type=bool),
    }

    move_group = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[moveit_config.to_dict(), move_group_configuration],
        additional_env={"DISPLAY": os.environ.get("DISPLAY", "")},
    )

    return LaunchDescription([
        DeclareLaunchArgument("allow_trajectory_execution", default_value="false"),
        DeclareLaunchArgument("publish_monitored_planning_scene", default_value="true"),
        DeclareLaunchArgument("use_sim_time", default_value="false"),
        move_group,
    ])
