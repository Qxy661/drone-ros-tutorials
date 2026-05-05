# 01 - Hello ROS2

## 目标

创建第一个 ROS2 节点，理解节点的基本结构。

## 学到什么

- ROS2 节点是什么
- 如何创建一个 Python 节点
- 如何编译和运行

## 步骤

### 1. 创建包

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python hello_ros2 --dependencies rclpy
```

### 2. 编写节点

编辑 `hello_ros2/hello_ros2/hello_node.py`:

```python
import rclpy
from rclpy.node import Node

class HelloNode(Node):
    def __init__(self):
        super().__init__('hello_node')
        self.get_logger().info('Hello ROS2! I am a node.')
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0

    def timer_callback(self):
        self.count += 1
        self.get_logger().info(f'Hello #{self.count}')

def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### 3. 注册节点

编辑 `setup.py`:

```python
entry_points={
    'console_scripts': [
        'hello_node = hello_ros2.hello_node:main',
    ],
},
```

### 4. 编译运行

```bash
cd ~/ros2_ws
colcon build --packages-select hello_ros2
source install/setup.bash
ros2 run hello_ros2 hello_node
```

## 预期输出

```
[INFO] [hello_node]: Hello ROS2! I am a node.
[INFO] [hello_node]: Hello #1
[INFO] [hello_node]: Hello #2
...
```

## 思考题

1. `rclpy.spin(node)` 是做什么的？
2. 如果不创建 timer，节点会怎样？
3. `get_logger()` 和 `print()` 有什么区别？
