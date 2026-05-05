"""Build all 10 tutorial packages with proper ROS2 structure."""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

def wf(path, content):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  OK: {path}')

# ============================================================
# .gitignore
# ============================================================
wf('.gitignore', '''__pycache__/
*.py[cod]
*.egg-info/
build/
install/
log/
*.swp
*.swo
*~
.DS_Store
''')

# ============================================================
# Helper: generate setup.py, setup.cfg, package.xml
# ============================================================
def make_package(pkg_dir, pkg_name, version, description, scripts, deps=None):
    """Create standard ament_python package files."""
    deps = deps or ['rclpy', 'std_msgs']

    # setup.py
    scripts_entry = ',\n            '.join(
        f'"{s[0]} = {s[1]}"' for s in scripts
    )
    wf(f'{pkg_dir}/setup.py', f'''from setuptools import find_packages, setup

package_name = "{pkg_name}"

setup(
    name=package_name,
    version="{version}",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="tutorials",
    maintainer_email="dev@example.com",
    description="{description}",
    license="MIT",
    tests_require=["pytest"],
    entry_points={{
        "console_scripts": [
            {scripts_entry}
        ],
    }},
)
''')

    # setup.cfg
    wf(f'{pkg_dir}/setup.cfg', f'''[develop]
script_dir=$base/lib/{pkg_name}
[install]
install_scripts=$base/lib/{pkg_name}
''')

    # package.xml
    exec_deps = '\\n'.join(f'  <exec_depend>{d}</exec_depend>' for d in deps)
    wf(f'{pkg_dir}/package.xml', f'''<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>{pkg_name}</name>
  <version>{version}</version>
  <description>{description}</description>
  <maintainer email="dev@example.com">tutorials</maintainer>
  <license>MIT</license>

  <buildtool_depend>ament_python</buildtool_depend>

{exec_deps}

  <test_depend>python3-pytest</test_depend>

  <export>
    <build_type>ament_python</build_type>
  </export>
</package>
''')

    # resource file
    wf(f'{pkg_dir}/resource/{pkg_name}', '')

    # __init__.py
    wf(f'{pkg_dir}/{pkg_name}/__init__.py', '')

# ============================================================
# 01 - Hello ROS2
# ============================================================
make_package('01-hello-ros2', 'tutorials_01_hello', '0.1.0',
    'Hello ROS2 - first node tutorial',
    [('hello_node', 'tutorials_01_hello.hello_node:main')])

wf('01-hello-ros2/tutorials_01_hello/hello_node.py', '''"""01 - Hello ROS2: 你的第一个 ROS2 节点

学习要点:
- rclpy.init() / rclpy.spin() 生命周期
- Node 类的继承和使用
- 定时器回调 (Timer callback)
- 日志输出 (get_logger vs print)

运行:
    ros2 run tutorials_01_hello hello_node
"""
import rclpy
from rclpy.node import Node


class HelloNode(Node):
    def __init__(self):
        super().__init__('hello_node')
        self.count = 0
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Hello ROS2! 节点已启动')

    def timer_callback(self):
        self.count += 1
        self.get_logger().info(f'Hello ROS2! 第 {self.count} 次问候')


def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 02 - Pub-Sub
# ============================================================
make_package('02-pub-sub', 'tutorials_02_pubsub', '0.1.0',
    'Publisher-Subscriber tutorial',
    [('talker', 'tutorials_02_pubsub.talker:main'),
     ('listener', 'tutorials_02_pubsub.listener:main')],
    deps=['rclpy', 'std_msgs'])

wf('02-pub-sub/tutorials_02_pubsub/talker.py', '''"""02 - Pub-Sub: 发布者 (Talker)

学习要点:
- 创建发布者 (Publisher)
- 发布消息到话题 (Topic)
- 消息类型 (std_msgs/String)

运行:
    ros2 run tutorials_02_pubsub talker
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, '/chatter', 10)
        self.count = 0
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.get_logger().info('Talker 已启动, 发布到 /chatter')

    def timer_callback(self):
        self.count += 1
        msg = String()
        msg.data = f'Hello ROS2! 第 {self.count} 条消息'
        self.pub.publish(msg)
        self.get_logger().info(f'发布: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

wf('02-pub-sub/tutorials_02_pubsub/listener.py', '''"""02 - Pub-Sub: 订阅者 (Listener)

学习要点:
- 创建订阅者 (Subscriber)
- 订阅话题并处理消息
- 回调函数签名

运行:
    ros2 run tutorials_02_pubsub listener
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.sub = self.create_subscription(
            String, '/chatter', self.listener_callback, 10)
        self.get_logger().info('Listener 已启动, 等待 /chatter 消息')

    def listener_callback(self, msg):
        self.get_logger().info(f'收到: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = Listener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 03 - Parameters
# ============================================================
make_package('03-parameters', 'tutorials_03_params', '0.1.0',
    'ROS2 Parameters tutorial',
    [('param_node', 'tutorials_03_params.param_node:main')],
    deps=['rclpy', 'std_msgs'])

wf('03-parameters/tutorials_03_params/param_node.py', '''"""03 - Parameters: ROS2 参数系统

学习要点:
- 声明参数 (declare_parameter)
- 获取参数 (get_parameter)
- 运行时修改参数

运行:
    ros2 run tutorials_03_params param_node

测试修改参数:
    ros2 param set param_node speed 5.0
"""
import rclpy
from rclpy.node import Node


class ParamNode(Node):
    def __init__(self):
        super().__init__('param_node')
        self.declare_parameter('speed', 1.0)
        self.declare_parameter('mode', 'auto')
        self.declare_parameter('debug', False)

        self.timer = self.create_timer(2.0, self.timer_callback)
        self.get_logger().info('ParamNode 已启动')

    def timer_callback(self):
        speed = self.get_parameter('speed').value
        mode = self.get_parameter('mode').value
        debug = self.get_parameter('debug').value
        self.get_logger().info(
            f'参数 -> speed={speed}, mode={mode}, debug={debug}')


def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 04 - Launch
# ============================================================
make_package('04-launch', 'tutorials_04_launch', '0.1.0',
    'Launch files tutorial',
    [],
    deps=['rclpy', 'std_msgs', 'tutorials_02_pubsub', 'tutorials_03_params'])

os.makedirs(os.path.join(BASE, '04-launch/launch'), exist_ok=True)

wf('04-launch/launch/demo.launch.py', '''"""04 - Launch: 启动多个节点

学习要点:
- LaunchDescription
- Node action
- 同时启动多个节点

运行:
    ros2 launch tutorials_04_launch demo.launch.py
"""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tutorials_02_pubsub',
            executable='talker',
            name='my_talker',
            output='screen',
        ),
        Node(
            package='tutorials_02_pubsub',
            executable='listener',
            name='my_listener',
            output='screen',
        ),
        Node(
            package='tutorials_03_params',
            executable='param_node',
            name='my_param_node',
            parameters=[{'speed': 3.0, 'mode': 'fast'}],
            output='screen',
        ),
    ])
''')

# ============================================================
# 05 - Sensor Sim
# ============================================================
make_package('05-sensor-sim', 'tutorials_05_sensor', '0.1.0',
    'Sensor simulation tutorial',
    [('sensor_sim', 'tutorials_05_sensor.sensor_sim:main')],
    deps=['rclpy', 'std_msgs'])

wf('05-sensor-sim/tutorials_05_sensor/sensor_sim.py', '''"""05 - Sensor Simulation: 模拟带噪声的传感器

学习要点:
- 模拟传感器数据 (正弦波 + 高斯噪声)
- Float64 消息类型
- 参数控制噪声和频率

运行:
    ros2 run tutorials_05_sensor sensor_sim

查看数据:
    ros2 topic echo /sensor/data
"""
import math
import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SensorSimulator(Node):
    def __init__(self):
        super().__init__('sensor_sim')
        self.declare_parameter('noise_std', 0.1)
        self.declare_parameter('frequency', 2.0)

        noise_std = self.get_parameter('noise_std').value
        freq = self.get_parameter('frequency').value
        self.noise_std = noise_std

        self.pub = self.create_publisher(Float64, '/sensor/data', 10)
        self.t = 0.0
        self.timer = self.create_timer(1.0 / freq, self.timer_callback)
        self.get_logger().info(
            f'SensorSim started: noise={noise_std}, freq={freq}Hz')

    def timer_callback(self):
        self.t += 0.1
        true_value = math.sin(self.t)
        noise = random.gauss(0, self.noise_std)
        msg = Float64()
        msg.data = true_value + noise
        self.pub.publish(msg)
        self.get_logger().info(
            f'true={true_value:.3f} noisy={msg.data:.3f}',
            throttle_duration_sec=1.0)


def main(args=None):
    rclpy.init(args=args)
    node = SensorSimulator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 06 - PID Controller
# ============================================================
make_package('06-pid-controller', 'tutorials_06_pid', '0.1.0',
    'PID controller tutorial',
    [('pid_node', 'tutorials_06_pid.pid_node:main')],
    deps=['rclpy', 'std_msgs'])

wf('06-pid-controller/tutorials_06_pid/pid_node.py', '''"""06 - PID Controller: PID 反馈控制

学习要点:
- PID 算法: u = Kp*e + Ki*integral(e) + Kd*de/dt
- 订阅传感器数据, 发布控制输出
- 参数调优: Kp, Ki, Kd

运行:
    ros2 run tutorials_06_pid pid_node

需要先启动传感器:
    ros2 run tutorials_05_sensor sensor_sim
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class PIDControllerNode(Node):
    def __init__(self):
        super().__init__('pid_node')
        self.declare_parameter('kp', 1.0)
        self.declare_parameter('ki', 0.1)
        self.declare_parameter('kd', 0.05)
        self.declare_parameter('target', 0.5)

        self.kp = self.get_parameter('kp').value
        self.ki = self.get_parameter('ki').value
        self.kd = self.get_parameter('kd').value
        self.target = self.get_parameter('target').value

        self.integral = 0.0
        self.prev_error = 0.0

        self.sub = self.create_subscription(
            Float64, '/sensor/data', self.control_callback, 10)
        self.pub = self.create_publisher(
            Float64, '/control/output', 10)
        self.get_logger().info(
            f'PID started: Kp={self.kp} Ki={self.ki} Kd={self.kd} '
            f'target={self.target}')

    def control_callback(self, msg):
        error = self.target - msg.data
        self.integral += error * 0.1  # dt = 0.1s
        derivative = (error - self.prev_error) / 0.1
        self.prev_error = error

        output = self.kp * error + self.ki * self.integral + self.kd * derivative

        out_msg = Float64()
        out_msg.data = output
        self.pub.publish(out_msg)
        self.get_logger().info(
            f'error={error:.3f} output={output:.3f}',
            throttle_duration_sec=0.5)


def main(args=None):
    rclpy.init(args=args)
    node = PIDControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 07 - TF Transform
# ============================================================
make_package('07-tf-transform', 'tutorials_07_tf', '0.1.0',
    'TF2 coordinate transform tutorial',
    [('tf_broadcaster', 'tutorials_07_tf.tf_broadcaster:main')],
    deps=['rclpy', 'geometry_msgs', 'tf2_ros'])

wf('07-tf-transform/tutorials_07_tf/tf_broadcaster.py', '''"""07 - TF Transform: 坐标变换广播

学习要点:
- TF2 坐标变换系统
- TransformBroadcaster
- 四元数旋转表示
- frame_id / child_frame_id

运行:
    ros2 run tutorials_07_tf tf_broadcaster

查看变换:
    ros2 run tf2_ros tf2_echo world robot
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile

from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class TFBroadcaster(Node):
    def __init__(self):
        super().__init__('tf_broadcaster')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.t = 0.0
        self.timer = self.create_timer(0.05, self.timer_callback)
        self.get_logger().info('TF Broadcaster 已启动: world -> robot')

    def timer_callback(self):
        self.t += 0.05

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'robot'

        # 圆周运动
        radius = 2.0
        t.transform.translation.x = radius * math.cos(self.t)
        t.transform.translation.y = radius * math.sin(self.t)
        t.transform.translation.z = 0.0

        # 朝向运动方向 (四元数)
        yaw = self.t + math.pi / 2
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = math.sin(yaw / 2)
        t.transform.rotation.w = math.cos(yaw / 2)

        self.tf_broadcaster.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)
    node = TFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 08 - Image Processing
# ============================================================
make_package('08-image-processing', 'tutorials_08_image', '0.1.0',
    'Image processing with OpenCV tutorial',
    [('image_processor', 'tutorials_08_image.image_processor:main')],
    deps=['rclpy', 'sensor_msgs', 'cv_bridge'])

wf('08-image-processing/tutorials_08_image/image_processor.py', '''"""08 - Image Processing: ROS2 + OpenCV 图像处理

学习要点:
- cv_bridge: ROS Image <-> OpenCV 转换
- Canny 边缘检测
- 订阅/发布图像话题

运行:
    ros2 run tutorials_08_image image_processor

需要摄像头或图像源发布到 /camera/image_raw
"""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

import cv2
import numpy as np


class ImageProcessor(Node):
    def __init__(self):
        super().__init__('image_processor')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10)
        self.pub = self.create_publisher(
            Image, '/camera/processed', 10)
        self.get_logger().info('ImageProcessor 已启动')
        self.get_logger().info('等待 /camera/image_raw ...')

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception as e:
            self.get_logger().error(f'cv_bridge 转换失败: {e}')
            return

        # 灰度 + Canny 边缘检测
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)

        # 发布处理后的图像
        try:
            edge_msg = self.bridge.cv2_to_imgmsg(edges, 'mono8')
            edge_msg.header = msg.header
            self.pub.publish(edge_msg)
        except Exception as e:
            self.get_logger().error(f'图像发布失败: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = ImageProcessor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
''')

# ============================================================
# 09 - Simple Nav (FIXED)
# ============================================================
make_package('09-simple-nav', 'tutorials_09_nav', '0.1.0',
    'Waypoint navigation with MAVROS tutorial',
    [('simple_navigator', 'tutorials_09_nav.simple_navigator:main')],
    deps=['rclpy', 'geometry_msgs', 'std_msgs', 'mavros_msgs'])

os.makedirs(os.path.join(BASE, '09-simple-nav/launch'), exist_ok=True)

wf('09-simple-nav/launch/nav_test.launch.py', '''from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tutorials_09_nav',
            executable='simple_navigator',
            parameters=[{'test_mode': True}],
            output='screen',
        ),
    ])
''')

wf('09-simple-nav/tutorials_09_nav/simple_navigator.py', '''"""09 - Simple Navigation: MAVROS 航点导航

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
''')

# ============================================================
# 10 - Gesture Control (FIXED: split into 2 nodes)
# ============================================================
make_package('10-gesture-control', 'tutorials_10_gesture', '0.1.0',
    'Gesture control with MediaPipe tutorial',
    [('gesture_detector', 'tutorials_10_gesture.gesture_detector:main'),
     ('gesture_commander', 'tutorials_10_gesture.gesture_commander:main')],
    deps=['rclpy', 'std_msgs', 'geometry_msgs', 'mavros_msgs'])

wf('10-gesture-control/tutorials_10_gesture/gesture_detector.py', '''"""10 - Gesture Control: 手势检测节点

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
''')

wf('10-gesture-control/tutorials_10_gesture/gesture_commander.py', '''"""10 - Gesture Control: 手势命令映射节点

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
''')

print('\\n=== All 10 tutorial packages created ===')
print('Total packages: 10')
