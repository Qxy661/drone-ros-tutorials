# 03 - 参数服务器

## 目标

学习 ROS2 参数的声明、获取和动态设置。

## 学到什么

- 声明参数及默认值
- 从命令行传入参数
- 参数回调和动态更新

## 源码

- `tutorials_03_params/param_node.py` - 参数示例节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_03_params
source install/setup.bash

# 使用默认参数
ros2 run tutorials_03_params param_node

# 覆盖参数
ros2 run tutorials_03_params param_node --ros-args -p frequency:=5.0 -p message:=Hi
```

## 预期输出

```
[INFO] [param_node]: Parameter 'frequency' changed to: 5.0
[INFO] [param_node]: Parameter 'message' changed to: Hi
[INFO] [param_node]: [5.0Hz] Hi
[INFO] [param_node]: [5.0Hz] Hi
```

## 代码说明

- 声明 3 个参数: `frequency`, `message`, `debug`
- 使用参数回调实时响应参数变化
- 根据 `frequency` 参数控制消息发布频率

## 运行时修改参数

```bash
# 查看参数
ros2 param list
ros2 param get /param_node frequency

# 动态修改
ros2 param set /param_node frequency 10.0
```

## 思考题

1. 参数回调在什么时候被调用？
2. `declare_parameter` 的第三个参数有什么作用？
3. 如何在 Launch 文件中设置参数？
