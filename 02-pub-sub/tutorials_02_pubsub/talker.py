"""02 - Pub-Sub: 发布者 (Talker)

学习要点:
- 创建发布者 (Publisher)
- 发布消息到话题 (Topic)
- 消息类型 (std_msgs/String)

运行:
    ros2 run tutorials_02_pubsub talker
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, '/chatter', 10)
        self.count = 0
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.get_logger().info('Talker 已启动, 发布到 /chatter')

    def timer_callback(self):
        self.count += 1
        msg = String()
        msg.data = f'Hello ROS2! 第 {self.count} 条消息'
        self.pub.publish(msg)
        self.get_logger().info(f'发布: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
