# ROS2 + 飞控入门项目集

从零开始，通过 10 个小项目学会 ROS2 和无人机控制。每个项目都是完整的 ROS2 Python 包，可以直接编译运行。

## 项目列表

| # | 项目 | 难度 | 学什么 | 目录 |
|---|------|------|--------|------|
| 01 | Hello ROS2 | 入门 | 节点/话题/服务 | `01-hello-ros2` |
| 02 | 发布-订阅 | 入门 | Publisher/Subscriber | `02-pub-sub` |
| 03 | 参数服务器 | 入门 | 参数声明/获取/设置 | `03-parameters` |
| 04 | Launch 多节点 | 入门 | Launch 文件编写 | `04-launch` |
| 05 | 模拟传感器 | 初级 | 传感器数据模拟 | `05-sensor-sim` |
| 06 | PID 控制器 | 初级 | PID 反馈控制 | `06-pid-controller` |
| 07 | 坐标变换 | 初级 | TF2 坐标变换 | `07-tf-transform` |
| 08 | 图像处理 | 中级 | OpenCV + ROS2 | `08-image-processing` |
| 09 | 简单导航 | 中级 | MAVROS 航点导航 | `09-simple-nav` |
| 10 | 手势控制 | 中级 | MediaPipe + 飞控 | `10-gesture-control` |

## 学习路线

```
01 -> 02 -> 03 -> 04    ROS2 基础: 节点、通信、参数、Launch
  |
  v
05 -> 06 -> 07          控制基础: 传感器、PID、坐标变换
  |
  v
08 -> 09 -> 10          综合应用: 视觉、导航、手势控制
```

## 环境要求

| 项目 | 版本 |
|------|------|
| OS | Windows 11 + WSL2 Ubuntu 22.04 |
| ROS2 | Humble Hawksbill |
| Python | 3.10+ |
| PX4 (09/10) | PX4-Autopilot v1.14+ |
| MAVROS (09/10) | ros-humble-mavros |

## 快速开始

### 1. 安装 ROS2 (WSL2)

```bash
# 添加 ROS2 源
sudo apt update && sudo apt install -y software-properties-common
sudo add-apt-repository universe
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# 安装 ROS2 Humble
sudo apt update && sudo apt upgrade -y
sudo apt install -y ros-humble-ros-base python3-colcon-common-extensions

# 安装额外依赖
sudo apt install -y ros-humble-tf2-ros ros-humble-cv-bridge

# 添加到 bashrc
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
```

### 2. 克隆并编译

```bash
# 创建工作空间
mkdir -p ~/tutorials_ws/src
cd ~/tutorials_ws/src

# 克隆仓库
git clone https://github.com/Qxy661/drone-ros-tutorials.git
mv drone-ros-tutorials/* .
mv drone-ros-tutorials/.* . 2>/dev/null
rm -rf drone-ros-tutorials

# 编译
cd ~/tutorials_ws
colcon build --symlink-install

# 加载环境
source install/setup.bash
```

### 3. 运行示例

```bash
# 运行 Hello World
ros2 run tutorials_01_hello hello_node

# 运行发布者
ros2 run tutorials_02_pubsub talker

# 另一个终端运行订阅者
ros2 run tutorials_02_pubsub listener

# 运行参数示例
ros2 run tutorials_03_params param_node --ros-args -p frequency:=5.0

# 运行 Launch 文件
ros2 launch tutorials_04_launch demo.launch.py
```

### 4. 仅编译单个包

```bash
colcon build --packages-select tutorials_01_hello
```

## 项目结构

每个项目都是标准的 ROS2 Python 包:

```
01-hello-ros2/
  setup.py            # 包构建配置
  setup.cfg           # 安装路径配置
  package.xml         # 包元数据和依赖
  resource/           # 资源标识文件
  tutorials_01_hello/ # Python 源码
    __init__.py
    hello_node.py     # 节点入口
  README.md           # 项目说明
```

## 依赖关系

```
tutorials_01_hello      → rclpy
tutorials_02_pubsub     → rclpy, std_msgs
tutorials_03_params     → rclpy
tutorials_04_launch     → rclpy, launch, launch_ros
tutorials_05_sensor     → rclpy, std_msgs
tutorials_06_pid        → rclpy, geometry_msgs, std_msgs
tutorials_07_tf         → rclpy, tf2_ros, geometry_msgs
tutorials_08_image      → rclpy, sensor_msgs, cv_bridge, opencv
tutorials_09_nav        → rclpy, geometry_msgs, mavros_msgs
tutorials_10_gesture    → rclpy, std_msgs, sensor_msgs, mediapipe, opencv
```

## MAVROS 项目 (09/10) 额外设置

项目 09 和 10 需要 PX4 SITL 仿真环境:

```bash
# 终端1: 启动 PX4 SITL
cd ~/PX4-Autopilot
make px4_sitl gz_x500

# 终端2: 启动 MAVROS
ros2 launch mavros px4.launch.py fcu_url:=udp://14540@14556

# 终端3: 启动导航节点
source ~/tutorials_ws/install/setup.bash
ros2 launch tutorials_09_nav nav_test.launch.py
```

## 常见问题

**colcon build 报错找不到包?**
确保在工作空间根目录运行，且 `source install/setup.bash` 已执行。

**ros2 run 找不到节点?**
检查包名和节点名是否匹配: `ros2 pkg executables <包名>`

**MAVROS 连接失败?**
确认 PX4 SITL 已启动，MAVROS 的 `fcu_url` 参数正确。

## 贡献

这是个人学习项目，欢迎提 Issue 讨论。
