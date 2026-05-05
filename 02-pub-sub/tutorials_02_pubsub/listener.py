"""02 - Pub-Sub: 订阅者 (Listener)

学习要点:
- 创建订阅者 (Subscriber)
- 订阅话题并处理消息
- 回调函数签名

运行:
    ros2 run tutorials_02_pubsub listener
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.sub = self.create_subscription(
            String, '/chatter', self.listener_callback, 10)
        self.get_logger().info('Listener 已启动, 等待 /chatter 消息')

    def listener_callback(self, msg):
        self.get_logger().info(f'收到: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = Listener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
