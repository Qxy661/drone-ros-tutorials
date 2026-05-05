"""06 - PID Controller: PID 反馈控制

学习要点:
- PID 算法: u = Kp*e + Ki*integral(e) + Kd*de/dt
- 订阅传感器数据, 发布控制输出
- 参数调优: Kp, Ki, Kd

运行:
    ros2 run tutorials_06_pid pid_node

需要先启动传感器:
    ros2 run tutorials_05_sensor sensor_sim
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class PIDControllerNode(Node):
    def __init__(self):
        super().__init__('pid_node')
        self.declare_parameter('kp', 1.0)
        self.declare_parameter('ki', 0.1)
        self.declare_parameter('kd', 0.05)
        self.declare_parameter('target', 0.5)

        self.kp = self.get_parameter('kp').value
        self.ki = self.get_parameter('ki').value
        self.kd = self.get_parameter('kd').value
        self.target = self.get_parameter('target').value

        self.integral = 0.0
        self.prev_error = 0.0

        self.sub = self.create_subscription(
            Float64, '/sensor/data', self.control_callback, 10)
        self.pub = self.create_publisher(
            Float64, '/control/output', 10)
        self.get_logger().info(
            f'PID started: Kp={self.kp} Ki={self.ki} Kd={self.kd} '
            f'target={self.target}')

    def control_callback(self, msg):
        error = self.target - msg.data
        self.integral += error * 0.1  # dt = 0.1s
        derivative = (error - self.prev_error) / 0.1
        self.prev_error = error

        output = self.kp * error + self.ki * self.integral + self.kd * derivative

        out_msg = Float64()
        out_msg.data = output
        self.pub.publish(out_msg)
        self.get_logger().info(
            f'error={error:.3f} output={output:.3f}',
            throttle_duration_sec=0.5)


def main(args=None):
    rclpy.init(args=args)
    node = PIDControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
