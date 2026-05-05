# ROS2 + 飞控入门项目集

从零开始，通过 10 个小项目学会 ROS2 和无人机控制。

## 项目列表

| # | 项目 | 难度 | 学什么 | 目录 |
|---|------|------|--------|------|
| 01 | Hello ROS2 | 入门 | 节点/话题/服务 | 01-hello-ros2 |
| 02 | 发布-订阅 | 入门 | Publisher/Subscriber | 02-pub-sub |
| 03 | 参数服务器 | 入门 | 参数声明/获取/设置 | 03-parameters |
| 04 | Launch 多节点 | 入门 | Launch 文件编写 | 04-launch |
| 05 | 模拟传感器 | 初级 | 传感器数据模拟 | 05-sensor-sim |
| 06 | PID 控制器 | 初级 | PID 反馈控制 | 06-pid-controller |
| 07 | 坐标变换 | 初级 | TF2 坐标变换 | 07-tf-transform |
| 08 | 图像处理 | 中级 | OpenCV + ROS2 | 08-image-processing |
| 09 | 简单导航 | 中级 | 航点导航 | 09-simple-nav |
| 10 | 手势控制 | 中级 | MediaPipe + 飞控 | 10-gesture-control |

## 学习顺序

```
01 -> 02 -> 03 -> 04 (ROS2 基础)
  |
  v
05 -> 06 -> 07 (控制基础)
  |
  v
08 -> 09 -> 10 (综合应用)
```

## 环境要求

- Windows + WSL2 Ubuntu 22.04
- ROS2 Humble
- Python 3.10+

## 如何使用

```bash
# 克隆仓库
git clone https://github.com/Qxy661/drone-ros-tutorials.git
cd drone-ros-tutorials

# 进入某个项目
cd 01-hello-ros2

# 按照 README 操作
```

## 贡献

这是个人学习项目，欢迎提 Issue 讨论。
