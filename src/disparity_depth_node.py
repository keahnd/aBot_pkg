#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from stereo_msgs.msg import DisparityImage
from sensor_msgs.msg import Image
import numpy as np
from cv_bridge import CvBridge

class DisparityToDepth(Node):
    def __init__(self):
        super().__init__('disparity_to_depth')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(DisparityImage, '/stereo/disparity', self.callback, 10)
        self.pub = self.create_publisher(Image, '/stereo/depth', 10)

    def callback(self, msg):
        disp = self.bridge.imgmsg_to_cv2(msg.image)
        depth = np.zeros_like(disp)
        mask = disp > 0
        depth[mask] = (msg.f * msg.t) / disp[mask]
        depth_msg = self.bridge.cv2_to_imgmsg(depth, encoding='32FC1')
        depth_msg.header = msg.header
        self.pub.publish(depth_msg)

def main(args=None):
    rclpy.init(args=args)
    node = DisparityToDepth()
    rclpy.spin(node)

if __name__ == '__main__':
    main()