# 02 - 发布-订阅

## 目标

创建发布者和订阅者，理解话题通信。

## 学到什么

- 如何发布消息到话题
- 如何从话题订阅消息
- 消息类型是什么

## 步骤

### 1. 创建包

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python pub_sub_demo --dependencies rclpy std_msgs
```

### 2. 编写发布者

`pub_sub_demo/pub_sub_demo/talker.py`:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, '/chatter', 10)
        self.timer = self.create_timer(0.5, self.publish_msg)
        self.count = 0

    def publish_msg(self):
        msg = String()
        msg.data = f'Hello from talker #{self.count}'
        self.pub.publish(msg)
        self.get_logger().info(f'Published: {msg.data}')
        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

### 3. 编写订阅者

`pub_sub_demo/pub_sub_demo/listener.py`:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.sub = self.create_subscription(
            String, '/chatter', self.callback, 10)

    def callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = Listener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

### 4. 注册节点

```python
entry_points={
    'console_scripts': [
        'talker = pub_sub_demo.talker:main',
        'listener = pub_sub_demo.listener:main',
    ],
},
```

### 5. 运行

```bash
# 终端1: 发布者
ros2 run pub_sub_demo talker

# 终端2: 订阅者
ros2 run pub_sub_demo listener
```

## 思考题

1. 如果发布者和订阅者的主题名不一样会怎样？
2. `10` 在 `create_publisher` 中是什么意思？
3. 一个话题可以有多个订阅者吗？
