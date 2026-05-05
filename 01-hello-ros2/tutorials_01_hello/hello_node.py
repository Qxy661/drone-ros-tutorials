"""01 - Hello ROS2: 你的第一个 ROS2 节点

学习要点:
- rclpy.init() / rclpy.spin() 生命周期
- Node 类的继承和使用
- 定时器回调 (Timer callback)
- 日志输出 (get_logger vs print)

运行:
    ros2 run tutorials_01_hello hello_node
"""
import rclpy
from rclpy.node import Node


class HelloNode(Node):
    def __init__(self):
        super().__init__('hello_node')
        self.count = 0
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Hello ROS2! 节点已启动')

    def timer_callback(self):
        self.count += 1
        self.get_logger().info(f'Hello ROS2! 第 {self.count} 次问候')


def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
