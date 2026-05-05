from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tutorials_09_nav',
            executable='simple_navigator',
            parameters=[{'test_mode': True}],
            output='screen',
        ),
    ])
