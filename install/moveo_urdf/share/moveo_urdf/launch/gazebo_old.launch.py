from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([FindPackageShare("gazebo_ros"), "launch", "gazebo.launch.py"])
        )
    )

    static_tf = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        arguments=["--frame-id", "base_link", "--child-frame-id", "base_footprint"],
        output="screen",
    )

    spawn_entity = Node(
        package="gazebo_ros",
        executable="spawn_entity.py",
        arguments=[
            "-entity", "moveo_urdf",
            "-file", PathJoinSubstitution([FindPackageShare("moveo_urdf"), "urdf", "moveo_urdf.urdf"]),
        ],
        output="screen",
    )

    fake_joint_calibration = ExecuteProcess(
        cmd=["ros2", "topic", "pub", "--once", "/calibrated", "std_msgs/msg/Bool", "{data: true}"],
        output="screen",
    )

    return LaunchDescription([
        gazebo,
        static_tf,
        spawn_entity,
        fake_joint_calibration,
    ])
