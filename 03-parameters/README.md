# 03 - 参数服务器

## 目标

学习 ROS2 参数系统的使用。

## 学到什么

- 如何声明参数
- 如何获取和设置参数
- 如何用 YAML 文件配置参数

## 代码

```python
import rclpy
from rclpy.node import Node

class ParamNode(Node):
    def __init__(self):
        super().__init__('param_node')

        # 声明参数
        self.declare_parameter('speed', 1.0)
        self.declare_parameter('mode', 'auto')
        self.declare_parameter('debug', False)

        # 获取参数
        self.speed = self.get_parameter('speed').value
        self.mode = self.get_parameter('mode').value
        self.debug = self.get_parameter('debug').value

        self.get_logger().info(f'speed={self.speed}, mode={self.mode}, debug={self.debug}')

        # 定时打印参数
        self.timer = self.create_timer(2.0, self.print_params)

    def print_params(self):
        # 实时获取参数 (可以在运行时修改)
        self.speed = self.get_parameter('speed').value
        self.get_logger().info(f'Current speed: {self.speed}')

def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 运行节点
ros2 run pub_sub_demo param_node

# 查看参数
ros2 param list /param_node

# 修改参数
ros2 param set /param_node speed 2.5
```

## YAML 配置文件

`config/params.yaml`:

```yaml
param_node:
  ros__parameters:
    speed: 1.5
    mode: manual
    debug: true
```

在 Launch 文件中加载:

```python
Node(
    package='pub_sub_demo',
    executable='param_node',
    parameters=[config],
)
```

## 思考题

1. 参数和话题有什么区别？
2. 什么时候用参数，什么时候用话题？
3. 参数修改后需要重启节点吗？
