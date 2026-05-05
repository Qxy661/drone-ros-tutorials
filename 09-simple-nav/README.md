# 09 - 简单导航

## 目标

实现一个简单的航点导航系统。

## 学到什么

- 航点导航的概念
- 如何控制无人机移动到目标点
- 状态机的设计

## 代码

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from mavros_msgs.srv import CommandBool, SetMode
import math

class SimpleNavigator(Node):
    def __init__(self):
        super().__init__('simple_navigator')

        # 航点列表
        self.waypoints = [
            (0, 0, 3),
            (5, 0, 3),
            (5, 5, 3),
            (0, 5, 3),
            (0, 0, 3),
        ]
        self.current_wp = 0

        # 位置发布
        self.pos_pub = self.create_publisher(
            PoseStamped, '/mavros/setpoint_position/local', 10)

        # 服务客户端
        self.arming_client = self.create_client(
            CommandBool, '/mavros/cmd/arming')
        self.set_mode_client = self.create_client(
            SetMode, '/mavros/set_mode')

        # 定时器
        self.timer = self.create_timer(0.5, self.navigate)

    def navigate(self):
        if self.current_wp >= len(self.waypoints):
            self.get_logger().info('All waypoints reached!')
            return

        # 当前航点
        wp = self.waypoints[self.current_wp]

        # 发布位置
        msg = PoseStamped()
        msg.header.frame_id = 'map'
        msg.pose.position.x = float(wp[0])
        msg.pose.position.y = float(wp[1])
        msg.pose.position.z = float(wp[2])
        self.pos_pub.publish(msg)

        self.get_logger().info(
            f'Going to waypoint {self.current_wp}: {wp}')

        # 简单判断到达 (实际需要检查位置反馈)
        # 这里用定时切换
        self.current_wp += 1

def main(args=None):
    rclpy.init(args=args)
    node = SimpleNavigator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试 (仿真)

```bash
# 终端1: PX4 SITL
cd ~/PX4-Autopilot && make px4_sitl_default gazebo

# 终端2: MAVROS
ros2 launch mavros px4.launch.py fcu_url:=udp://14540@14556

# 终端3: 导航
ros2 run tutorials simple_navigator
```

## 思考题

1. 如何判断无人机是否到达航点？
2. 如果中间有障碍物怎么办？
3. 如何优化航点顺序？
