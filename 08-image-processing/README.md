# 08 - 图像处理

## 目标

用 OpenCV 处理摄像头图像，学习 ROS2 与视觉的集成。

## 学到什么

- cv_bridge 转换 ROS Image 和 OpenCV 图像
- 边缘检测 (Canny)
- 彩色图像处理 (HSV 颜色空间)

## 源码

- `tutorials_08_image/image_processor.py` - 图像处理节点

## 编译运行

```bash
cd ~/tutorials_ws
colcon build --packages-select tutorials_08_image
source install/setup.bash

# 运行图像处理 (需要摄像头或图像话题)
ros2 run tutorials_08_image image_processor

# 用 rqt 查看结果
ros2 run rqt_image_view rqt_image_view /camera/processed
```

## 预期输出

```
[INFO] [image_processor]: Image processor started
[INFO] [image_processor]: Processed frame: 640x480
```

## 代码说明

- 订阅 `/camera/image_raw` 话题
- 使用 `cv_bridge` 将 ROS Image 转为 OpenCV 格式
- 处理: 灰度转换 + Canny 边缘检测
- 发布处理后的图像到 `/camera/processed`

## 测试 (无摄像头)

```bash
# 用 ROS2 的 image_tools 包生成测试图像
ros2 run image_tools cam2image --ros-args -p frequency:=10.0
```

## 思考题

1. cv_bridge 的作用是什么？
2. 图像处理的常见步骤有哪些？
3. 在无人机项目中，图像处理用于什么？
