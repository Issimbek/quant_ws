#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Путь к сцене tables.scene
    scene_file = os.path.join(
        get_package_share_directory('moveit_pnp_server'),
        'meshes',
        'tables.scene'
    )

    # Путь к launch MoveIt2 demo
    panda_moveit_launch = os.path.join(
        get_package_share_directory('panda_moveit_config'),
        'launch',
        'demo.launch.py'
    )

    return LaunchDescription([
        # --- MoveIt2 demo launch ---
        Node(
            package='launch_ros',
            executable='launch',
            arguments=[panda_moveit_launch],
            output='screen',
        ),

        # --- Node для публикации сцены ---
        #Node(
            #package='moveit_pnp_server',
            #executable='moveit_publish_scene_from_text',
            #name='moveit_publish_scene_from_text',
            #output='screen',
            #arguments=[scene_file]
        #),

        # --- Статические TF: pick_table ---
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='pick_table_frame_publisher',
            output='screen',
            arguments=['0.4', '0', '0.3', '0', '0', '0', 'world', 'pick_table']
        ),

        # --- Статические TF: place_table ---
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='place_table_frame_publisher',
            output='screen',
            arguments=['0', '0.4', '0.3', '0', '0', '0', 'world', 'place_table']
        ),
    ])
