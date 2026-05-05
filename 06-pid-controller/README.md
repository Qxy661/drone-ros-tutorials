# 06 - PID 控制器

## 目标

实现一个 PID 控制器，控制模拟系统。

## 学到什么

- PID 的三个分量
- 如何实现反馈控制
- 如何调整 PID 参数

## 代码

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class PIDController(Node):
    def __init__(self):
        super().__init__('pid_controller')

        # PID 参数
        self.declare_parameter('kp', 1.0)
        self.declare_parameter('ki', 0.0)
        self.declare_parameter('kd', 0.0)
        self.declare_parameter('target', 5.0)

        # 状态
        self.integral = 0.0
        self.prev_error = 0.0
        self.current_value = 0.0

        # 订阅当前值
        self.sub = self.create_subscription(
            Float64, '/sensor/data', self.sensor_callback, 10)

        # 发布控制量
        self.pub = self.create_publisher(Float64, '/control/output', 10)

        self.timer = self.create_timer(0.1, self.control_loop)

    def sensor_callback(self, msg):
        self.current_value = msg.data

    def control_loop(self):
        # 获取参数
        kp = self.get_parameter('kp').value
        ki = self.get_parameter('ki').value
        kd = self.get_parameter('kd').value
        target = self.get_parameter('target').value

        # 计算误差
        error = target - self.current_value

        # PID
        self.integral += error * 0.1
        derivative = (error - self.prev_error) / 0.1
        output = kp * error + ki * self.integral + kd * derivative
        self.prev_error = error

        # 发布
        msg = Float64()
        msg.data = output
        self.pub.publish(msg)

        self.get_logger().info(
            f'target={target:.2f} current={self.current_value:.2f} '
            f'error={error:.2f} output={output:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = PIDController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 终端1: 传感器模拟
ros2 run tutorials sensor_sim

# 终端2: PID 控制器
ros2 run tutorials pid_controller

# 调参
ros2 param set /pid_controller kp 2.0
ros2 param set /pid_controller target 3.0
```

## 练习

1. 只用 P 控制，观察响应
2. 加 D，观察振荡减弱
3. 加 I，观察稳态误差消除
