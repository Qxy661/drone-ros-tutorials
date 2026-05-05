# 02 - 发布-订阅

## 目标

实现 ROS2 的发布-订阅通信模式。

## 学到什么

- Publisher 发布消息到话题
- Subscriber 订阅话题接收消息
- 消息类型和 QoS 设置

## 源码

- `tutorials_02_pubsub/talker.py` - 发布者节点
- `tutorials_02_pubsub/listener.py` - 订阅者节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_02_pubsub
source install/setup.bash

# 终端1: 发布者
ros2 run tutorials_02_pubsub talker

# 终端2: 订阅者
ros2 run tutorials_02_pubsub listener
```

## 预期输出

**Talker:**
```
[INFO] [talker]: Publishing: 'Hello ROS2 #1'
[INFO] [talker]: Publishing: 'Hello ROS2 #2'
```

**Listener:**
```
[INFO] [listener]: Received: 'Hello ROS2 #1'
[INFO] [listener]: Received: 'Hello ROS2 #2'
```

## 代码说明

- Talker 每 0.5 秒发布一条 String 消息到 `/chatter` 话题
- Listener 订阅 `/chatter`，收到消息后打印
- 使用 `std_msgs/msg/String` 消息类型

## 调试命令

```bash
# 查看所有话题
ros2 topic list

# 查看话题信息
ros2 topic info /chatter

# 手动发布消息
ros2 topic pub /chatter std_msgs/msg/String "data: 'test'"

# 查看发布频率
ros2 topic hz /chatter
```

## 思考题

1. 如果发布者和订阅者的主题名不一样会怎样？
2. `10` 在 `create_publisher` 中是什么意思？
3. 一个话题可以有多个订阅者吗？
