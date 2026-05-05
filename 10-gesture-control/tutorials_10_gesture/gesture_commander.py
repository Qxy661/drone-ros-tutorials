"""10 - Gesture Control: 手势命令映射节点

学习要点:
- 订阅手势, 映射为无人机命令
- 通过 MAVROS 控制无人机
- 状态机: IDLE -> ARMING -> HOVERING -> LANDING

运行 (测试模式):
    ros2 run tutorials_10_gesture gesture_commander --ros-args -p test_mode:=true

运行 (真机):
    ros2 run tutorials_10_gesture gesture_commander
"""
import json
import time

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy

from std_msgs.msg import String
from geometry_msgs.msg import PoseStamped, TwistStamped
from mavros_msgs.msg import State
from mavros_msgs.srv import CommandBool, SetMode


class DroneState:
    IDLE = 'idle'
    ARMING = 'arming'
    HOVERING = 'hovering'
    MOVING = 'moving'
    LANDING = 'landing'


class GestureCommander(Node):
    def __init__(self):
        super().__init__('gesture_commander')

        self.declare_parameter('test_mode', True)
        self.declare_parameter('takeoff_alt', 2.0)
        self.declare_parameter('forward_vel', 0.5)
        self.declare_parameter('forward_dur', 2.0)

        self.test_mode = self.get_parameter('test_mode').value
        self.takeoff_alt = self.get_parameter('takeoff_alt').value
        self.forward_vel = self.get_parameter('forward_vel').value
        self.forward_dur = self.get_parameter('forward_dur').value

        self.drone_state = DroneState.IDLE
        self.fcu_connected = False
        self.armed = False
        self.move_start = 0.0

        qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.create_subscription(String, '/gesture', self._gesture_cb, qos)

        if not self.test_mode:
            self.state_sub = self.create_subscription(
                State, '/mavros/state', self._state_cb, 10)
            self.pos_pub = self.create_publisher(
                PoseStamped, '/mavros/setpoint_position/local', 10)
            self.vel_pub = self.create_publisher(
                TwistStamped, '/mavros/setpoint_velocity/cmd_vel', 10)
            self.arming_client = self.create_client(
                CommandBool, '/mavros/cmd/arming')
            self.set_mode_client = self.create_client(
                SetMode, '/mavros/set_mode')

        self.timer = self.create_timer(0.1, self._update)
        mode = 'TEST' if self.test_mode else 'REAL'
        self.get_logger().info(f'GestureCommander started ({mode})')

    def _state_cb(self, msg):
        self.fcu_connected = msg.connected
        self.armed = msg.armed

    def _gesture_cb(self, msg):
        try:
            data = json.loads(msg.data)
            gid = data['gesture_id']
        except (json.JSONDecodeError, KeyError):
            return

        if gid == 1:  # open_palm -> 起飞
            if self.drone_state == DroneState.IDLE:
                self.get_logger().info('>>> 起飞指令')
                self.drone_state = DroneState.ARMING
        elif gid == 2:  # fist -> 降落
            if self.drone_state in (DroneState.HOVERING, DroneState.MOVING):
                self.get_logger().info('>>> 降落指令')
                self.drone_state = DroneState.LANDING
        elif gid == 3:  # thumbs_up -> 前进
            if self.drone_state == DroneState.HOVERING:
                self.get_logger().info('>>> 前进指令')
                self.drone_state = DroneState.MOVING
                self.move_start = time.time()

    def _update(self):
        if self.drone_state == DroneState.ARMING:
            if self.test_mode:
                self.get_logger().info('[TEST] 起飞 -> HOVERING')
                self.drone_state = DroneState.HOVERING
            else:
                self._set_mode('GUIDED')
                self._arm(True)
                if self.armed:
                    msg = PoseStamped()
                    msg.header.stamp = self.get_clock().now().to_msg()
                    msg.pose.position.z = self.takeoff_alt
                    self.pos_pub.publish(msg)
                    self.drone_state = DroneState.HOVERING

        elif self.drone_state == DroneState.MOVING:
            if time.time() - self.move_start > self.forward_dur:
                self.drone_state = DroneState.HOVERING
                if not self.test_mode:
                    vel = TwistStamped()
                    vel.header.stamp = self.get_clock().now().to_msg()
                    self.vel_pub.publish(vel)  # stop
                self.get_logger().info('前进完成')
            elif not self.test_mode:
                vel = TwistStamped()
                vel.header.stamp = self.get_clock().now().to_msg()
                vel.twist.linear.x = self.forward_vel
                self.vel_pub.publish(vel)

        elif self.drone_state == DroneState.LANDING:
            if self.test_mode:
                self.get_logger().info('[TEST] 降落 -> IDLE')
                self.drone_state = DroneState.IDLE
            else:
                self._set_mode('LAND')
                if not self.armed:
                    self.drone_state = DroneState.IDLE

    def _set_mode(self, mode):
        if not self.set_mode_client.wait_for_service(timeout_sec=1.0):
            return
        req = SetMode.Request()
        req.custom_mode = mode
        self.set_mode_client.call_async(req)

    def _arm(self, arm):
        if not self.arming_client.wait_for_service(timeout_sec=1.0):
            return
        req = CommandBool.Request()
        req.value = arm
        self.arming_client.call_async(req)


def main(args=None):
    rclpy.init(args=args)
    node = GestureCommander()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
