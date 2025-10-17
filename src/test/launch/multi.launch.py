from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='test',
            namespace='sanlinn',
            executable='talker',
            name='talker_node'
        ),
        Node(
            package='test',
            namespace='sanlinn',
            executable='listener',
            name='listener_node'
        ),
 ])
