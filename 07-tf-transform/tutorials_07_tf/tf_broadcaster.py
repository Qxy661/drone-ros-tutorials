"""07 - TF Transform: 坐标变换广播

学习要点:
- TF2 坐标变换系统
- TransformBroadcaster
- 四元数旋转表示
- frame_id / child_frame_id

运行:
    ros2 run tutorials_07_tf tf_broadcaster

查看变换:
    ros2 run tf2_ros tf2_echo world robot
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile

from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class TFBroadcaster(Node):
    def __init__(self):
        super().__init__('tf_broadcaster')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.t = 0.0
        self.timer = self.create_timer(0.05, self.timer_callback)
        self.get_logger().info('TF Broadcaster 已启动: world -> robot')

    def timer_callback(self):
        self.t += 0.05

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'robot'

        # 圆周运动
        radius = 2.0
        t.transform.translation.x = radius * math.cos(self.t)
        t.transform.translation.y = radius * math.sin(self.t)
        t.transform.translation.z = 0.0

        # 朝向运动方向 (四元数)
        yaw = self.t + math.pi / 2
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = math.sin(yaw / 2)
        t.transform.rotation.w = math.cos(yaw / 2)

        self.tf_broadcaster.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)
    node = TFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
