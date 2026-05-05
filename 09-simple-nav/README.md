# 09 - 简单导航

## 目标

实现 MAVROS 航点导航，控制无人机按顺序飞到多个目标点。

## 学到什么

- MAVROS 与 PX4 的通信
- 航点导航的状态机设计
- Offboard 模式和位置控制

## 源码

- `tutorials_09_nav/simple_navigator.py` - 导航节点
- `tutorials_09_nav/launch/nav_test.launch.py` - Launch 文件

## 前置要求

需要 PX4 SITL 仿真环境:

```bash
# 安装 PX4 (如果未安装)
git clone https://github.com/PX4/PX4-Autopilot.git --recursive
cd PX4-Autopilot
bash Tools/setup/ubuntu.sh

# 安装 MAVROS
sudo apt install ros-humble-mavros ros-humble-mavros-extras
```

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_09_nav
source install/setup.bash

# 终端1: PX4 SITL
cd ~/PX4-Autopilot
make px4_sitl gz_x500

# 终端2: MAVROS
ros2 launch mavros px4.launch.py fcu_url:=udp://14540@14556

# 终端3: 导航
ros2 launch tutorials_09_nav nav_test.launch.py
```

## 预期输出

```
[INFO] [simple_navigator]: Waiting for FCU connection...
[INFO] [simple_navigator]: FCU connected, arming...
[INFO] [simple_navigator]: Armed, setting OFFBOARD mode
[INFO] [simple_navigator]: Taking off to 3.0m
[INFO] [simple_navigator]: Reached altitude, navigating waypoints
[INFO] [simple_navigator]: Going to waypoint 1: (5, 0, 3)
[INFO] [simple_navigator]: Reached waypoint 1
[INFO] [simple_navigator]: Going to waypoint 2: (5, 5, 3)
...
[INFO] [simple_navigator]: All waypoints reached, landing
```

## 代码说明

- 状态机: CONNECTED -> ARMED -> OFFBOARD -> TAKEOFF -> NAVIGATE -> LAND
- 订阅 `/mavros/state` 和 `/mavros/local_position/pose`
- 发布位置命令到 `/mavros/setpoint_position/local`
- 到达航点判断: 水平距离 < 0.5m

## 思考题

1. 为什么需要先发送 setpoint 再切换 OFFBOARD 模式？
2. 如何判断无人机是否到达航点？
3. 如果中间有障碍物怎么办？
