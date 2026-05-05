# 10 - 手势控制

## 目标

用手势控制无人机，综合运用前面学到的所有知识。

## 学到什么

- MediaPipe 手势识别
- 手势到无人机命令的映射
- 完整的控制系统架构

## 源码

- `tutorials_10_gesture/gesture_detector.py` - 手势识别节点
- `tutorials_10_gesture/gesture_commander.py` - 手势控制节点

## 前置要求

```bash
# 安装 MediaPipe 和 OpenCV
pip install mediapipe opencv-python

# 需要 PX4 SITL + MAVROS (同项目 09)
```

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_10_gesture
source install/setup.bash

# 终端1: PX4 SITL (同项目 09)
# 终端2: MAVROS (同项目 09)

# 终端3: 手势识别
ros2 run tutorials_10_gesture gesture_detector

# 终端4: 手势控制
ros2 run tutorials_10_gesture gesture_commander
```

## 预期输出

**gesture_detector:**
```
[INFO] [gesture_detector]: Gesture detector started
[INFO] [gesture_detector]: Detected: open_palm (confidence: 0.95)
[INFO] [gesture_detector]: Detected: thumbs_up (confidence: 0.88)
```

**gesture_commander:**
```
[INFO] [gesture_commander]: Received gesture: open_palm -> TAKEOFF
[INFO] [gesture_commander]: Taking off...
[INFO] [gesture_commander]: Received gesture: thumbs_up -> MOVE_FORWARD
[INFO] [gesture_commander]: Moving forward at 0.5 m/s
```

## 手势映射

| 手势 | 动作 | 说明 |
|------|------|------|
| Open Palm | 起飞 | 张开手掌 -> 解锁并起飞 |
| Fist | 降落 | 握拳 -> 缓慢降落 |
| Thumbs Up | 前进 | 竖拇指 -> 向前飞 |
| Peace | 悬停 | 比耶 -> 保持当前位置 |

## 代码说明

**gesture_detector:**
- 打开摄像头，MediaPipe 检测手部 21 个关键点
- 根据手指伸直/弯曲判断手势
- 发布手势名称到 `/gesture` 话题

**gesture_commander:**
- 订阅 `/gesture` 话题
- 状态机管理: IDLE -> TAKING_OFF -> FLYING -> LANDING
- 根据手势发布 MAVROS 速度/位置命令

## 思考题

1. 如何提高手势识别的准确率？
2. 如何处理误触发？(比如挥手时误识别)
3. 如何将手势映射到更复杂的飞行动作？
