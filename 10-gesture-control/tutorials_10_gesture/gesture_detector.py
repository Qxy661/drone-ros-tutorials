"""10 - Gesture Control: 手势检测节点

学习要点:
- MediaPipe Hands 手部关键点检测
- 基于关键点的手势分类
- 摄像头视频流处理

运行:
    ros2 run tutorials_10_gesture gesture_detector

依赖:
    pip install mediapipe opencv-python
"""
import json

import cv2
import mediapipe as mp

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


# 手势 ID
GESTURES = {
    0: 'none',
    1: 'open_palm',   # 张开手 -> 起飞
    2: 'fist',         # 握拳 -> 降落
    3: 'thumbs_up',    # 竖拇指 -> 前进
}


def classify_gesture(landmarks):
    """根据 21 个手部关键点分类手势."""
    if landmarks is None or len(landmarks) < 21:
        return 0

    def is_finger_extended(tip, pip):
        return landmarks[tip].y < landmarks[pip].y

    # 4 根手指 (拇指除外)
    fingers = [
        is_finger_extended(8, 6),   # 食指
        is_finger_extended(12, 10), # 中指
        is_finger_extended(16, 14), # 无名指
        is_finger_extended(20, 18), # 小指
    ]

    # 拇指: 用距离判断
    thumb_tip = landmarks[4]
    thumb_ip = landmarks[3]
    wrist = landmarks[0]
    tip_dist = ((thumb_tip.x - wrist.x)**2 + (thumb_tip.y - wrist.y)**2)**0.5
    ip_dist = ((thumb_ip.x - wrist.x)**2 + (thumb_ip.y - wrist.y)**2)**0.5
    thumb_ext = tip_dist > ip_dist * 1.1

    all_ext = [thumb_ext] + fingers

    if all(all_ext):
        return 1  # open_palm
    if not any(all_ext):
        return 2  # fist
    if thumb_ext and not any(fingers):
        return 3  # thumbs_up
    return 0


class GestureDetector(Node):
    def __init__(self):
        super().__init__('gesture_detector')

        self.declare_parameter('video_source', 0)
        src = self.get_parameter('video_source').value

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5,
        )

        self.cap = cv2.VideoCapture(int(src) if str(src).isdigit() else src)
        if not self.cap.isOpened():
            self.get_logger().error(f'无法打开摄像头: {src}')
            return

        self.pub = self.create_publisher(String, '/gesture', 10)
        self.timer = self.create_timer(1.0 / 30.0, self.process_frame)
        self.current_gesture = 0
        self.gesture_count = 0
        self.get_logger().info(f'GestureDetector started (source={src})')

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        gesture_id = 0
        if results.multi_hand_landmarks:
            landmarks = results.multi_hand_landmarks[0].landmark
            gesture_id = classify_gesture(landmarks)

        # 防抖: 连续 3 帧相同才发布
        if gesture_id == self.current_gesture:
            self.gesture_count += 1
        else:
            self.current_gesture = gesture_id
            self.gesture_count = 1

        if self.gesture_count >= 3 and gesture_id != 0:
            msg = String()
            msg.data = json.dumps({
                'gesture_id': gesture_id,
                'gesture': GESTURES[gesture_id],
            })
            self.pub.publish(msg)
            self.get_logger().info(
                f'手势: {GESTURES[gesture_id]}',
                throttle_duration_sec=1.0)

    def destroy_node(self):
        if hasattr(self, 'cap') and self.cap.isOpened():
            self.cap.release()
        if hasattr(self, 'hands'):
            self.hands.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = GestureDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
