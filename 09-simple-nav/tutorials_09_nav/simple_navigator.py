"""09 - Simple Navigation: MAVROS 航点导航

学习要点:
- MAVROS 集成: arming, 模式切换, 位置控制
- PoseStamped 消息
- 航点导航: 起飞 -> 航点序列 -> 降落
- 位置反馈 + 到位判定

运行 (测试模式):
    ros2 run tutorials_09_nav simple_navigator --ros-args -p test_mode:=true

运行 (真机模式, 需要 PX4 SITL):
    ros2 launch tutorials_09_nav nav_test.launch.py
"""
import json
import math
import time

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy

from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from mavros_msgs.msg import State
from mavros_msgs.srv import CommandBool, SetMode


class NavState:
    IDLE = 'idle'
    ARMING = 'arming'
    TAKING_OFF = 'taking_off'
    NAVIGATING = 'navigating'
    LANDING = 'landing'
    COMPLETE = 'complete'


class SimpleNavigator(Node):
    def __init__(self):
        super().__init__('simple_navigator')

        self.declare_parameter('test_mode', True)
        self.declare_parameter('takeoff_alt', 3.0)
        self.declare_parameter('wp_radius', 0.5)
        self.declare_parameter('cruise_speed', 1.0)

        self.test_mode = self.get_parameter('test_mode').value
        self.takeoff_alt = self.get_parameter('takeoff_alt').value
        self.wp_radius = self.get_parameter('wp_radius').value

        self.state = NavState.IDLE
        self.fcu_connected = False
        self.armed = False
        self.current_mode = ''
        self.local_pos = (0.0, 0.0, 0.0)

        # 航点: 正方形航线, 高度 3m
        self.waypoints = [
            (0.0, 0.0, 3.0),
            (5.0, 0.0, 3.0),
            (5.0, 5.0, 3.0),
            (0.0, 5.0, 3.0),
            (0.0, 0.0, 3.0),
        ]
        self.current_wp = 0

        qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT)

        if not self.test_mode:
            self.state_sub = self.create_subscription(
                State, '/mavros/state', self._state_cb, 10)
            self.pos_sub = self.create_subscription(
                PoseStamped, '/mavros/local_position/pose',
                self._pos_cb, qos)
            self.pos_pub = self.create_publisher(
                PoseStamped, '/mavros/setpoint_position/local', 10)
            self.arming_client = self.create_client(
                CommandBool, '/mavros/cmd/arming')
            self.set_mode_client = self.create_client(
                SetMode, '/mavros/set_mode')

        self.status_pub = self.create_publisher(String, '/nav/status', 10)
        self.timer = self.create_timer(0.1, self._update)

        mode = 'TEST' if self.test_mode else 'REAL'
        self.get_logger().info(f'SimpleNavigator started ({mode})')
        self.get_logger().info(f'航点数: {len(self.waypoints)}')
        self.state = NavState.ARMING

    def _state_cb(self, msg):
        self.fcu_connected = msg.connected
        self.armed = msg.armed
        self.current_mode = msg.mode

    def _pos_cb(self, msg):
        p = msg.pose.position
        self.local_pos = (p.x, p.y, p.z)

    def _update(self):
        if self.state == NavState.ARMING:
            if self.test_mode:
                self.get_logger().info('[TEST] Armed -> TAKING_OFF')
                self.state = NavState.TAKING_OFF
            else:
                self._set_mode('GUIDED')
                self._arm(True)
                if self.armed:
                    self.get_logger().info('Armed -> TAKING_OFF')
                    self.state = NavState.TAKING_OFF

        elif self.state == NavState.TAKING_OFF:
            if self.test_mode:
                self.get_logger().info('[TEST] Takeoff -> NAVIGATING')
                self.state = NavState.NAVIGATING
            else:
                self._send_position(0, 0, self.takeoff_alt)
                if self.local_pos[2] > self.takeoff_alt * 0.9:
                    self.get_logger().info('到达起飞高度 -> NAVIGATING')
                    self.state = NavState.NAVIGATING

        elif self.state == NavState.NAVIGATING:
            if self.current_wp >= len(self.waypoints):
                self.get_logger().info('所有航点完成 -> LANDING')
                self.state = NavState.LANDING
                return

            wp = self.waypoints[self.current_wp]
            if self.test_mode:
                self.get_logger().info(
                    f'[TEST] 航点 {self.current_wp}: {wp}')
                self.current_wp += 1
            else:
                self._send_position(*wp)
                dist = math.sqrt(
                    (self.local_pos[0] - wp[0])**2 +
                    (self.local_pos[1] - wp[1])**2 +
                    (self.local_pos[2] - wp[2])**2)
                if dist < self.wp_radius:
                    self.get_logger().info(
                        f'到达航点 {self.current_wp} (距离={dist:.2f}m)')
                    self.current_wp += 1

        elif self.state == NavState.LANDING:
            if self.test_mode:
                self.get_logger().info('[TEST] 降落完成 -> COMPLETE')
                self.state = NavState.COMPLETE
            else:
                self._set_mode('LAND')
                if not self.armed:
                    self.get_logger().info('已降落 -> COMPLETE')
                    self.state = NavState.COMPLETE

        self._publish_status()

    def _send_position(self, x, y, z):
        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.pose.position.x = x
        msg.pose.position.y = y
        msg.pose.position.z = z
        self.pos_pub.publish(msg)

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

    def _publish_status(self):
        status = {
            'state': self.state,
            'current_wp': self.current_wp,
            'total_wps': len(self.waypoints),
            'position': list(self.local_pos),
        }
        msg = String()
        msg.data = json.dumps(status)
        self.status_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = SimpleNavigator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
