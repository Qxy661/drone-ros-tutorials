"""04 - Launch: 启动多个节点

学习要点:
- LaunchDescription
- Node action
- 同时启动多个节点

运行:
    ros2 launch tutorials_04_launch demo.launch.py
"""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tutorials_02_pubsub',
            executable='talker',
            name='my_talker',
            output='screen',
        ),
        Node(
            package='tutorials_02_pubsub',
            executable='listener',
            name='my_listener',
            output='screen',
        ),
        Node(
            package='tutorials_03_params',
            executable='param_node',
            name='my_param_node',
            parameters=[{'speed': 3.0, 'mode': 'fast'}],
            output='screen',
        ),
    ])
