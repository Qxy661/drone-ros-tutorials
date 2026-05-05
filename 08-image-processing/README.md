# 08 - 图像处理

## 目标

用 OpenCV 处理摄像头图像。

## 学到什么

- 如何在 ROS2 中使用 OpenCV
- cv_bridge 的用法
- 基本图像处理

## 代码

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ImageProcessor(Node):
    def __init__(self):
        super().__init__('image_processor')
        self.bridge = CvBridge()

        # 订阅摄像头
        self.sub = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10)

        # 发布处理后的图像
        self.pub = self.create_publisher(
            Image, '/camera/processed', 10)

        self.get_logger().info('Image processor started')

    def image_callback(self, msg):
        # ROS Image -> OpenCV
        cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')

        # 处理: 转灰度 + 边缘检测
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)

        # OpenCV -> ROS Image
        result = self.bridge.cv2_to_imgmsg(edges, 'mono8')
        self.pub.publish(result)

def main(args=None):
    rclpy.init(args=args)
    node = ImageProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 启动摄像头 (USB 摄像头)
ros2 run usb_cam usb_cam_node_exe

# 运行图像处理
ros2 run tutorials image_processor

# 查看结果
ros2 run rqt_image_view rqt_image_view /camera/processed
```

## 思考题

1. cv_bridge 的作用是什么？
2. 图像处理的常见步骤有哪些？
3. 在无人机项目中，图像处理用于什么？
