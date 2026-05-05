"""05 - Sensor Simulation: 模拟带噪声的传感器

学习要点:
- 模拟传感器数据 (正弦波 + 高斯噪声)
- Float64 消息类型
- 参数控制噪声和频率

运行:
    ros2 run tutorials_05_sensor sensor_sim

查看数据:
    ros2 topic echo /sensor/data
"""
import math
import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SensorSimulator(Node):
    def __init__(self):
        super().__init__('sensor_sim')
        self.declare_parameter('noise_std', 0.1)
        self.declare_parameter('frequency', 2.0)

        noise_std = self.get_parameter('noise_std').value
        freq = self.get_parameter('frequency').value
        self.noise_std = noise_std

        self.pub = self.create_publisher(Float64, '/sensor/data', 10)
        self.t = 0.0
        self.timer = self.create_timer(1.0 / freq, self.timer_callback)
        self.get_logger().info(
            f'SensorSim started: noise={noise_std}, freq={freq}Hz')

    def timer_callback(self):
        self.t += 0.1
        true_value = math.sin(self.t)
        noise = random.gauss(0, self.noise_std)
        msg = Float64()
        msg.data = true_value + noise
        self.pub.publish(msg)
        self.get_logger().info(
            f'true={true_value:.3f} noisy={msg.data:.3f}',
            throttle_duration_sec=1.0)


def main(args=None):
    rclpy.init(args=args)
    node = SensorSimulator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
