"""08 - Image Processing: ROS2 + OpenCV 图像处理

学习要点:
- cv_bridge: ROS Image <-> OpenCV 转换
- Canny 边缘检测
- 订阅/发布图像话题

运行:
    ros2 run tutorials_08_image image_processor

需要摄像头或图像源发布到 /camera/image_raw
"""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

import cv2
import numpy as np


class ImageProcessor(Node):
    def __init__(self):
        super().__init__('image_processor')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10)
        self.pub = self.create_publisher(
            Image, '/camera/processed', 10)
        self.get_logger().info('ImageProcessor 已启动')
        self.get_logger().info('等待 /camera/image_raw ...')

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception as e:
            self.get_logger().error(f'cv_bridge 转换失败: {e}')
            return

        # 灰度 + Canny 边缘检测
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)

        # 发布处理后的图像
        try:
            edge_msg = self.bridge.cv2_to_imgmsg(edges, 'mono8')
            edge_msg.header = msg.header
            self.pub.publish(edge_msg)
        except Exception as e:
            self.get_logger().error(f'图像发布失败: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = ImageProcessor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
