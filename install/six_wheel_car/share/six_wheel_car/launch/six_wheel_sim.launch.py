from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, ExecuteProcess
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    # 1. Setup paths to find the files within the package
    pkg_share = FindPackageShare('six_wheel_car').find('six_wheel_car')
    description_path = os.path.join(pkg_share, 'description', 'six_wheel_car.urdf.xacro')
    config_path = os.path.join(pkg_share, 'config', 'six_wheel_car_controllers.yaml')
    gazebo_ros_share = FindPackageShare('gazebo_ros').find('gazebo_ros')

    # 2. Convert XACRO model to URDF string for robot_state_publisher and spawning
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name='xacro')]),
        ' ',
        description_path,
    ])

    # 3. Robot State Publisher Node: publishes the robot's joint states and transforms
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_content}],
    )

    # 4. Start Gazebo simulation environment
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_share, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': 'empty.world'}.items(), # Launch Gazebo with a basic empty world
    )

    # 5. Spawn the robot into the Gazebo world using the URDF data
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'six_wheel_car'],
        output='screen',
    )

    # 6. Load the joint state broadcaster (required for ros2_control to monitor joint states)
    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster', '-c', '/controller_manager'],
        output='screen',
    )

    # 7. Load the skid_steer_controller (the main movement controller)
    skid_steer_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['skid_steer_controller', '-c', '/controller_manager'],
        output='screen',
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher_node,
        spawn_entity,
        joint_state_broadcaster_spawner,
        skid_steer_controller_spawner,
    ])
