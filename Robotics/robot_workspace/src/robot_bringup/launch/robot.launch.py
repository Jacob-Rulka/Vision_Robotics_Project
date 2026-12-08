"""Launch file for camera_pkg and perception_pkg nodes."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    """Create launch description starting camera and YOLO perception nodes."""
    device_index_arg = DeclareLaunchArgument(
        'device_index',
        default_value='0',
        description='Camera device index for cv2.VideoCapture',
    )
    source_arg = DeclareLaunchArgument(
        'source',
        default_value='',
        description='Optional video/image file, directory, or "synthetic"',
    )
    fps_arg = DeclareLaunchArgument(
        'fps',
        default_value='10.0',
        description='Camera publish rate in frames per second',
    )
    save_images_arg = DeclareLaunchArgument(
        'save_images',
        default_value='false',
        description='Whether camera_node should save captured frames to disk',
    )
    confidence_arg = DeclareLaunchArgument(
        'confidence_threshold',
        default_value='0.5',
        description='YOLO detection confidence threshold',
    )
    publish_annotated_arg = DeclareLaunchArgument(
        'publish_annotated',
        default_value='true',
        description='Whether yolo_node publishes annotated images',
    )
    show_window_arg = DeclareLaunchArgument(
        'show_window',
        default_value='false',
        description='Whether yolo_node displays an OpenCV window',
    )

    camera_node = Node(
        package='camera_pkg',
        executable='camera_node',
        name='camera_publisher',
        output='screen',
        parameters=[{
            'device_index': LaunchConfiguration('device_index'),
            'source': LaunchConfiguration('source'),
            'fps': LaunchConfiguration('fps'),
            'save_images': LaunchConfiguration('save_images'),
        }],
    )

    yolo_node = Node(
        package='perception_pkg',
        executable='yolo_node',
        name='yolo_subscriber_node',
        output='screen',
        additional_env={'TORCH_CPP_LOG_LEVEL': 'ERROR'},
        parameters=[{
            'confidence_threshold': LaunchConfiguration('confidence_threshold'),
            'publish_annotated': LaunchConfiguration('publish_annotated'),
            'show_window': LaunchConfiguration('show_window'),
        }],
    )

    return LaunchDescription([
        device_index_arg,
        source_arg,
        fps_arg,
        save_images_arg,
        confidence_arg,
        publish_annotated_arg,
        show_window_arg,
        camera_node,
        yolo_node,
    ])
