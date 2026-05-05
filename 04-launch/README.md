# 04 - Launch 多节点

## 目标

编写 Launch 文件同时启动多个节点。

## 学到什么

- Python Launch 文件编写
- 节点参数传递
- 条件启动和分组

## 源码

- `tutorials_04_launch/launch/demo.launch.py` - Launch 文件

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_04_launch
source install/setup.bash

# 启动 Launch 文件 (同时启动 talker + listener)
ros2 launch tutorials_04_launch demo.launch.py
```

## 预期输出

```
[INFO] [launch]: Talker node started
[INFO] [launch]: Listener node started
[INFO] [talker]: Publishing: 'Hello #1'
[INFO] [listener]: Received: 'Hello #1'
...
```

## 代码说明

Launch 文件使用 `generate_launch_description()`:
- `DeclareLaunchArgument` 声明可配置参数
- `Node` 描述要启动的节点
- 支持参数覆盖、命名空间、remapping

## 常用 Launch 命令

```bash
# 查看 Launch 文件参数
ros2 launch --print-args tutorials_04_launch demo.launch.py

# 传入参数
ros2 launch tutorials_04_launch demo.launch.py frequency:=10.0
```

## 思考题

1. Launch 文件和手动启动多个节点有什么区别？
2. 如何在 Launch 文件中设置节点的命名空间？
3. 如何实现条件启动 (某个参数为 true 时才启动某节点)？
