# 06 - PID 控制器

## 目标

实现 PID 控制器，控制模拟系统的输出。

## 学到什么

- PID 的三个分量 (P/I/D)
- 反馈控制的基本原理
- 参数调整对系统响应的影响

## 源码

- `tutorials_06_pid/pid_node.py` - PID 控制器节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_06_pid
source install/setup.bash

# 运行 PID 控制器
ros2 run tutorials_06_pid pid_node

# 调参
ros2 param set /pid_controller kp 2.0
ros2 param set /pid_controller target 3.0
```

## 预期输出

```
[INFO] [pid_controller]: target=5.00 current=0.00 error=5.00 output=5.00
[INFO] [pid_controller]: target=5.00 current=2.34 error=2.66 output=2.66
[INFO] [pid_controller]: target=5.00 current=4.12 error=0.88 output=0.88
```

## 代码说明

- 订阅 `/sensor/data` 获取当前值
- 计算 PID: `output = Kp*e + Ki*∫e + Kd*de/dt`
- 发布控制量到 `/control/output`
- 支持运行时调参

## 练习

1. 只用 P 控制 (Ki=0, Kd=0)，观察响应
2. 加 D (Kd=0.5)，观察振荡减弱
3. 加 I (Ki=0.1)，观察稳态误差消除

## 思考题

1. 为什么 P 太大会导致振荡？
2. 积分项的作用是什么？什么时候会出问题？
3. 微分项为什么能减少超调？
