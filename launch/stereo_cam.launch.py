from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
	left_cam_node = Node(
     	package='camera_ros',
		executable='camera_node',
		name='camera_left',
		namespace='stereo/left',
		parameters=[{
			'camera': 0,
			'width': 1280,
			'height': 720,
			'format': 'RGB888',
			'fps': 30,
		}],
		remappings=[
			('~/image_raw', '/stereo/left/image_raw'),
			('~/camera_info', '/stereo/left/camera_info'),
		]
  	)

	right_cam_node = Node(
    	package='camera_ros',
		executable='camera_node',
		name='camera_right',
		namespace='stereo/right',
		parameters=[{
			'camera': 1,
			'width': 1280,
			'height': 720,
			'format': 'RGB888',
			'fps': 30,
		}],
		remappings=[
			('~/image_raw', '/stereo/right/image_raw'),
			('~/camera_info', '/stereo/right/camera_info'),
		]
  	)
 
	left_cam_debayer=Node(
		package='image_proc',
		executable='debayer_node',
  		name='left_debayer',
  		remappings=[
			('image_raw', '/stereo/left/image_raw'),
			('image_color', '/stereo/left/image_color'),
			('image_mono', '/stereo/left/image_mono'),
		]
	)

	return LaunchDescription([
		left_cam_node,
		right_cam_node,
  		# left_cam_debayer,
	])