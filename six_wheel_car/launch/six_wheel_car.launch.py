from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue
import os

def generate_launch_description():
    # 1. Setup paths to find the files within the package
    pkg_share = FindPackageShare('six_wheel_car').find('six_wheel_car')
    description_path = os.path.join(pkg_share, 'description', 'six_wheel_car.urdf.xacro')
    config_path = os.path.join(pkg_share, 'config', 'six_wheel_car_controllers.yaml')
    gazebo_ros_share = FindPackageShare('gazebo_ros').find('gazebo_ros')

    # 2. Convert XACRO model to URDF string
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name='xacro')]),
        ' ',
        description_path,
    ])

    # 3. Parameter fix: Wrap the URDF output to be treated as a string
    robot_description = {'robot_description': robot_description_content}

    # 4. Robot State Publisher Node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description],
    )

    # 5. Start Gazebo simulation environment
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_share, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': 'empty.world'}.items(),
    )

    # 6. Spawn the robot into the Gazebo world
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'six_wheel_car', '-z', '0.1'],
        output='screen',
    )

    # 7. Controller manager with robot description and controller config
    controller_manager = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[
            robot_description,
            config_path
        ],
        output="screen",
    )

    # 8. Delayed joint state broadcaster spawner
    joint_state_broadcaster_spawner = TimerAction(
        period=3.0,
        actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=['joint_state_broadcaster', '-c', '/controller_manager'],
                output='screen',
            )
        ]
    )

    # 9. Delayed skid steer controller spawner
    skid_steer_controller_spawner = TimerAction(
        period=5.0,
        actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=['skid_steer_controller', '-c', '/controller_manager'],
                output='screen',
            )
        ]
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher_node,
        spawn_entity,
        controller_manager,
        joint_state_broadcaster_spawner,
        skid_steer_controller_spawner,
    ])
