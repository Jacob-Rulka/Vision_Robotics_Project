from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='first_package',
            executable='server_array',
            output="screen"
        ),
       Node(
            package='first_package',
            executable='client_array',
            output="screen"
      )
    ])