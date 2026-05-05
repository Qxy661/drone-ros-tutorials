# 04 - Launch 多节点

## 目标

学习 Launch 文件，同时启动多个节点。

## 代码

`launch/demo.launch.py`:

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='pub_sub_demo',
            executable='talker',
            name='my_talker',
            output='screen',
        ),
        Node(
            package='pub_sub_demo',
            executable='listener',
            name='my_listener',
            output='screen',
        ),
    ])
```

## 运行

```bash
ros2 launch pub_sub_demo demo.launch.py
```

## 思考题

1. `name` 和 `executable` 有什么区别？
2. 如何在 Launch 文件中传递参数？
3. 如何只启动部分节点？
