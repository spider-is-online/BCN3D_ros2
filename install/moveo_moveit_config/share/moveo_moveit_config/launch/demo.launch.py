import os
import sys

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, RegisterEventHandler, EmitEvent
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

sys.path.append(os.path.dirname(__file__))
from moveit_config import get_moveit_config


def launch_setup(context, *args, **kwargs):
    moveit_config = get_moveit_config()
    moveit_config_dict = moveit_config.to_dict()

    use_rviz = LaunchConfiguration("use_rviz")
    use_web_ui = LaunchConfiguration("use_web_ui")
    use_sim_time = LaunchConfiguration("use_sim_time")
    web_port = LaunchConfiguration("web_port")
    ros2_controllers = PathJoinSubstitution(
        [FindPackageShare("moveo_moveit_config"), "config", "ros2_controllers.yaml"]
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        parameters=[
            moveit_config.robot_description,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
    )

    static_tf = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        name="static_transform_publisher",
        output="screen",
        arguments=["--frame-id", "odom", "--child-frame-id", "base_link"],
        parameters=[{"use_sim_time": ParameterValue(use_sim_time, value_type=bool)}],
    )

    ros2_control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        output="screen",
        parameters=[
            moveit_config.robot_description,
            ros2_controllers,
            {"use_sim_time": ParameterValue(use_sim_time, value_type=bool)},
        ],
    )

    joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        output="screen",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager",
        ],
    )

    arm_controller = Node(
        package="controller_manager",
        executable="spawner",
        output="screen",
        arguments=[
            "arm_controller",
            "--controller-manager",
            "/controller_manager",
        ],
    )

    gripper_controller = Node(
        package="controller_manager",
        executable="spawner",
        output="screen",
        arguments=[
            "gripper_controller",
            "--controller-manager",
            "/controller_manager",
        ],
    )

    move_group_node = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[
            moveit_config_dict,
            {
                "allow_trajectory_execution": True,
                "use_sim_time": ParameterValue(use_sim_time, value_type=bool),
            },
        ],
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        arguments=[
            "-d",
            PathJoinSubstitution([FindPackageShare("moveo_moveit_config"), "launch", "moveit.rviz"]),
        ],
        parameters=[
            {
                "robot_description": moveit_config_dict["robot_description"],
                "robot_description_semantic": moveit_config_dict["robot_description_semantic"],
                "robot_description_kinematics": moveit_config_dict["robot_description_kinematics"],
                "robot_description_planning": moveit_config_dict["robot_description_planning"],
                "planning_pipelines": moveit_config_dict["planning_pipelines"],
                "use_sim_time": ParameterValue(use_sim_time, value_type=bool),
            }
        ],
        condition=IfCondition(use_rviz),
        remappings=[
            ("/tf", "tf"),
            ("/tf_static", "tf_static"),
        ],
    )

    web_ui_node = Node(
        package="moveo_moveit",
        executable="moveo_web_control.py",
        name="moveo_web_control",
        output="screen",
        parameters=[
            {
                "host": "0.0.0.0",
                "port": ParameterValue(web_port, value_type=int),
                "planning_group": "arm",
                "base_frame": "base_link",
                "ee_link": "Link_5",
                "use_sim_time": ParameterValue(use_sim_time, value_type=bool),
            }
        ],
        condition=IfCondition(use_web_ui),
    )

    return [
        RegisterEventHandler(
            event_handler=OnProcessExit(
                target_action=rviz_node,
                on_exit=[EmitEvent(event=Shutdown())],
            )
        ),
        RegisterEventHandler(
            event_handler=OnProcessExit(
                target_action=joint_state_broadcaster,
                on_exit=[arm_controller],
            )
        ),
        RegisterEventHandler(
            event_handler=OnProcessExit(
                target_action=arm_controller,
                on_exit=[gripper_controller],
            )
        ),
        RegisterEventHandler(
            event_handler=OnProcessExit(
                target_action=gripper_controller,
                on_exit=[move_group_node, rviz_node, web_ui_node],
            )
        ),
        robot_state_publisher,
        static_tf,
        ros2_control_node,
        joint_state_broadcaster,
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("use_rviz", default_value="true"),
        DeclareLaunchArgument("use_web_ui", default_value="true"),
        DeclareLaunchArgument("use_sim_time", default_value="false"),
        DeclareLaunchArgument("web_port", default_value="8080"),
        OpaqueFunction(function=launch_setup),
    ])
