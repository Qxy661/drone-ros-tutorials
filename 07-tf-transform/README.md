# 07 - 坐标变换

## 目标

学习 TF2 坐标变换系统。

## 学到什么

- 什么是坐标变换
- 如何发布和监听 TF
- 四元数表示旋转

## 源码

- `tutorials_07_tf/tf_broadcaster.py` - TF 广播节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_07_tf
source install/setup.bash

# 运行 TF 广播
ros2 run tutorials_07_tf tf_broadcaster

# 另一个终端查看 TF
ros2 run tf2_ros tf2_echo world robot

# 用 rviz2 可视化
rviz2
```

## 预期输出

**tf2_echo:**
```
At time 0.500
- Translation: [2.000, 0.000, 0.000]
- Rotation: [0.000, 0.000, 0.000, 1.000]
```

## 代码说明

- 机器人沿圆形路径运动 (半径 2m)
- 发布 `world -> robot` 坐标变换
- 使用 `TransformBroadcaster` 广播 TF
- 机器人朝向切线方向 (使用四元数)

## 思考题

1. 四元数和欧拉角的区别？
2. 为什么需要坐标变换？
3. 在无人机项目中，哪些坐标系需要变换？
