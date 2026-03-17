import os
import sys

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

sys.path.append(os.path.dirname(__file__))
from moveit_config import get_moveit_config


def generate_launch_description():
    moveit_config = get_moveit_config()
    launch_dir = PathJoinSubstitution([FindPackageShare("moveo_moveit_config"), "launch"])

    use_gui = LaunchConfiguration("use_gui")
    use_rviz = LaunchConfiguration("use_rviz")
    use_sim_time = LaunchConfiguration("use_sim_time")
    allow_trajectory_execution = LaunchConfiguration("allow_trajectory_execution")

    joint_state_publisher = Node(
        package="joint_state_publisher",
        executable="joint_state_publisher",
        parameters=[
            moveit_config.robot_description,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
        condition=UnlessCondition(use_gui),
        output="screen",
    )

    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        parameters=[
            moveit_config.robot_description,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
        condition=IfCondition(use_gui),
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

    static_tf = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        arguments=["--frame-id", "odom", "--child-frame-id", "base_link"],
        output="screen",
    )

    move_group = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([launch_dir, "/move_group.launch.py"]),
        launch_arguments={
            "allow_trajectory_execution": allow_trajectory_execution,
            "use_sim_time": use_sim_time,
        }.items(),
    )

    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([launch_dir, "/moveit_rviz.launch.py"]),
        condition=IfCondition(use_rviz),
        launch_arguments={"use_sim_time": use_sim_time}.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument("allow_trajectory_execution", default_value="false"),
        DeclareLaunchArgument("use_gui", default_value="true"),
        DeclareLaunchArgument("use_rviz", default_value="true"),
        DeclareLaunchArgument("use_sim_time", default_value="false"),
        static_tf,
        joint_state_publisher,
        joint_state_publisher_gui,
        robot_state_publisher,
        move_group,
        rviz,
    ])
