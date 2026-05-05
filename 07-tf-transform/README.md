# 07 - 坐标变换

## 目标

学习 TF2 坐标变换系统。

## 学到什么

- 什么是坐标变换
- 如何发布和监听 TF
- 坐标系的关系

## 代码

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
import math

class TFBroadcaster(Node):
    def __init__(self):
        super().__init__('tf_broadcaster')
        self.br = TransformBroadcaster(self)
        self.timer = self.create_timer(0.1, self.broadcast_tf)
        self.t = 0.0

    def broadcast_tf(self):
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'robot'

        # 机器人在世界坐标系中的位置
        t.transform.translation.x = math.cos(self.t) * 2.0
        t.transform.translation.y = math.sin(self.t) * 2.0
        t.transform.translation.z = 0.0

        # 朝向 (四元数)
        t.transform.rotation.w = 1.0

        self.br.sendTransform(t)
        self.t += 0.05

def main(args=None):
    rclpy.init(args=args)
    node = TFBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 运行
ros2 run tutorials tf_broadcaster

# 查看 TF
ros2 run tf2_ros tf2_echo world robot

# 用 rviz2 可视化
rviz2
```

## 思考题

1. 四元数和欧拉角的区别？
2. 为什么需要坐标变换？
3. 在无人机项目中，哪些坐标系需要变换？
