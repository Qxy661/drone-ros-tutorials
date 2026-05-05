# 05 - 模拟传感器

## 目标

模拟无人机传感器数据 (高度、速度、电池)。

## 学到什么

- 传感器数据的发布格式
- 数据融合的基本概念
- 定时器驱动的数据更新

## 源码

- `tutorials_05_sensor/sensor_sim.py` - 传感器模拟节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_05_sensor
source install/setup.bash

# 运行传感器模拟
ros2 run tutorials_05_sensor sensor_sim

# 另一个终端查看数据
ros2 topic echo /sensor/altitude
ros2 topic echo /sensor/status
```

## 预期输出

```
[INFO] [sensor_sim]: Altitude: 1.23m, Battery: 98.5%
[INFO] [sensor_sim]: Altitude: 2.45m, Battery: 97.2%
```

## 代码说明

- 模拟高度变化 (正弦波 + 噪声)
- 模拟电池消耗 (线性递减)
- 发布到 `/sensor/altitude` 和 `/sensor/status` 话题
- 使用 `std_msgs/String` JSON 格式

## 思考题

1. 为什么要在数据中加噪声？
2. 如何用 `ros2 topic hz` 检查发布频率？
3. 如果要模拟 GPS 数据，需要什么消息类型？
