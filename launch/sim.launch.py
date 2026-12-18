import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    world_file = os.path.join(repo_dir, 'worlds', 'parkur.world')
    xacro_file = os.path.join(repo_dir, 'urdf', 'ash_rover.urdf.xacro')
    meshes_dir = os.path.join(repo_dir, 'meshes')

    existing_model_path = os.environ.get('GAZEBO_MODEL_PATH', '')
    model_path = f"{repo_dir}:{existing_model_path}" if existing_model_path else repo_dir

    robot_description = ParameterValue(
        Command(['xacro ', xacro_file, ' meshes_dir:=', meshes_dir]),
        value_type=str,
    )

    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': world_file}.items(),
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': True,
        }],
        output='screen',
    )

    spawn_rover = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'ash_rover',
            '-x', '-4.6954',
            '-y', '4.5956',
            '-z', '0.3600',
            '-Y', '3.0785',
        ],
        output='screen',
    )

    return LaunchDescription([
        SetEnvironmentVariable('GAZEBO_MODEL_PATH', model_path),
        SetEnvironmentVariable('GAZEBO_MODEL_DATABASE_URI', ''),
        gazebo_launch,
        robot_state_publisher,
        spawn_rover,
    ])
