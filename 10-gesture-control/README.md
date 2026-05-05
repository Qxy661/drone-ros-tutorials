# 10 - 手势控制

## 目标

用手势控制无人机，综合运用前面学到的知识。

## 学到什么

- MediaPipe 手势识别
- 手势到命令的映射
- 完整的控制系统

## 代码

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import mediapipe as mp
import cv2

class GestureControl(Node):
    def __init__(self):
        super().__init__('gesture_control')

        # MediaPipe
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7)

        # 发布手势
        self.pub = self.create_publisher(String, '/gesture', 10)

        # 打开摄像头
        self.cap = cv2.VideoCapture(0)
        self.timer = self.create_timer(0.1, self.detect_gesture)

        self.get_logger().info('Gesture control started')

    def detect_gesture(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        # MediaPipe 处理
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[0]
            gesture = self.classify_gesture(hand)

            if gesture:
                msg = String()
                msg.data = gesture
                self.pub.publish(msg)
                self.get_logger().info(f'Gesture: {gesture}')

    def classify_gesture(self, hand):
        # 简化版: 检测手指是否伸直
        landmarks = hand.landmark
        fingers = []

        # 拇指
        if landmarks[4].x < landmarks[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # 其他手指
        for tip in [8, 12, 16, 20]:
            if landmarks[tip].y < landmarks[tip-2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        # 判断手势
        if sum(fingers) == 5:
            return 'open_palm'  # 张开手掌 -> 起飞
        elif sum(fingers) == 0:
            return 'fist'       # 握拳 -> 降落
        elif fingers == [1, 0, 0, 0, 0]:
            return 'thumbs_up'  # 竖拇指 -> 前进
        else:
            return None

def main(args=None):
    rclpy.init(args=args)
    node = GestureControl()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

## 测试

```bash
# 运行
ros2 run tutorials gesture_control

# 监听手势
ros2 topic echo /gesture
```

## 思考题

1. 如何提高手势识别的准确率？
2. 如何处理误触发？
3. 如何将手势映射到无人机控制？
