"""03 - Parameters: ROS2 参数系统

学习要点:
- 声明参数 (declare_parameter)
- 获取参数 (get_parameter)
- 运行时修改参数

运行:
    ros2 run tutorials_03_params param_node

测试修改参数:
    ros2 param set param_node speed 5.0
"""
import rclpy
from rclpy.node import Node


class ParamNode(Node):
    def __init__(self):
        super().__init__('param_node')
        self.declare_parameter('speed', 1.0)
        self.declare_parameter('mode', 'auto')
        self.declare_parameter('debug', False)

        self.timer = self.create_timer(2.0, self.timer_callback)
        self.get_logger().info('ParamNode 已启动')

    def timer_callback(self):
        speed = self.get_parameter('speed').value
        mode = self.get_parameter('mode').value
        debug = self.get_parameter('debug').value
        self.get_logger().info(
            f'参数 -> speed={speed}, mode={mode}, debug={debug}')


def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
