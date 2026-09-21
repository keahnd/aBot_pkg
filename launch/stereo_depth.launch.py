from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
	pkg_name = 'aBot_pkg'


	rect_left = Node(
		package='image_proc',
		executable='rectify_node',
		name='rectify_left',
		parameters=[{
			'approximate_sync': True,
			'queue_size': 10,
			'publish_compressed': True,
		}],
		remappings=[
			('image', '/stereo/left/image_raw'),
			('camera_info', '/stereo/left/camera_info'),
			('image_rect', '/stereo/left/image_rect'),
		]
	)

	rect_right = Node(
		package='image_proc',
		executable='rectify_node',
		name='rectify_right',
		parameters=[{
			'approximate_sync': True,
			'queue_size': 10,
			'publish_compressed': True,
		}],
		remappings=[
			('image', '/stereo/right/image_raw'),
			('camera_info', '/stereo/right/camera_info'),
			('image_rect', '/stereo/right/image_rect'),
		]
	)

	disp_node = Node(
		package='stereo_image_proc',
		executable='disparity_node',
		name='disparity',
		remappings=[
			('left/image_rect', '/stereo/left/image_rect'),
			('right/image_rect', '/stereo/right/image_rect'),
			('left/camera_info', '/stereo/left/camera_info'),
			('right/camera_info', '/stereo/right/camera_info'),
			('disparity', '/stereo/disparity'),
		],
		parameters=[{
			'approximate_sync': True,
		}]
	)

	pc_node = Node(
		package='stereo_image_proc',
		executable='point_cloud_node',
		name='point_cloud',
		remappings=[
			('left/image_rect_color', '/stereo/left/image_rect'), # Use left/image_rect for greyscale point cloud
			('right/image_rect', '/stereo/right/image_rect'),
			('left/camera_info', '/stereo/left/camera_info'),
			('right/camera_info', '/stereo/right/camera_info'),
			('disparity', '/stereo/disparity'),
			('points2', '/stereo/points2'),
		],
		parameters=[{
			'approximate_sync': True,
		}]
	)

	test_disp = Node(
		package=pkg_name,
		executable='disparity_depth_node.py',
		name='disparity_to_depth',
	)

	return LaunchDescription([
		rect_left,
		rect_right,
		disp_node,
		pc_node,
		test_disp,
	])