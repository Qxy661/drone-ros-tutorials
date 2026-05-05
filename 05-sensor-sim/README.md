# 05 - 模拟传感器

## 目标

模拟一个传感器节点，发布带噪声的数据。

## 学到什么

- 如何模拟传感器数据
- 如何添加噪声
- 如何用定时器控制发布频率

## 代码

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import random
import math

class SensorSimulator(Node):
    def __init__(self):
        super().__init__('sensor_sim')

        # 参数
        self.declare_parameter('noise_std', 0.1)
        self.declare_parameter('frequency', 10.0)

        # 发布者
        self.pub = self.create_publisher(Float64, '/sensor/data', 10)

        # 真实值 (正弦波)
        self.t = 0.0
        freq = self.get_parameter('frequency').value
        self.timer = self.create_timer(1.0/freq, self.publish_data)

    def publish_data(self):
        # 真实值
        true_value = math.sin(self.t)

        # 添加噪声
        noise_std = self.get_parameter('noise_std').value
        noise = random.gauss(0, noise_std)
        measured = true_value + noise

        # 发布
        msg = Float64()
        msg.data = measured
        self.pub.publish(msg)

        self.t += 0.1

def main(args=None):
    rclpy.init(args=args)
    node = SensorSimulator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 运行
ros2 run tutorials sensor_sim

# 监听
ros2 topic echo /sensor/data

# 修改噪声
ros2 param set /sensor_sim noise_std 0.5
```

## 思考题

1. 噪声大小对数据有什么影响？
2. 如何用卡尔曼滤波去除噪声？
3. 发布频率和定时器的关系？
