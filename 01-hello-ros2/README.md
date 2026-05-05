# 01 - Hello ROS2

## 目标

创建第一个 ROS2 节点，理解节点的基本结构。

## 学到什么

- ROS2 节点是什么
- 如何创建一个 Python 节点
- 如何编译和运行

## 源码

- `tutorials_01_hello/hello_node.py` - Hello World 节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_01_hello
source install/setup.bash
ros2 run tutorials_01_hello hello_node
```

## 预期输出

```
[INFO] [hello_node]: Hello ROS2! I am a node.
[INFO] [hello_node]: Hello #1
[INFO] [hello_node]: Hello #2
...
```

## 代码说明

`HelloNode` 继承自 `rclpy.node.Node`:
- 构造函数中创建 1 秒定时器
- 定时回调中递增计数器并打印日志
- `rclpy.spin()` 驱动节点事件循环

## 思考题

1. `rclpy.spin(node)` 是做什么的？
2. 如果不创建 timer，节点会怎样？
3. `get_logger()` 和 `print()` 有什么区别？
