# YOLOv8 实时物体检测 Demo

这是一个基于YOLOv8和OpenCV的实时物体检测项目，可以通过webcam实时检测和识别物体。

## 功能特性

- 🎥 实时webcam视频流处理
- 🔍 基于YOLOv8的物体检测
- 📊 实时显示检测结果和置信度
- 🎯 支持80种常见物体的检测
- 💻 简洁的控制台输出
- ⌨️ 按'q'键优雅退出

## 环境要求

- Python 3.8+
- 摄像头设备
- 足够的计算资源（推荐GPU加速）

## 安装步骤

1. 克隆项目到本地：
```bash
git clone <your-repo-url>
cd yolov8-object-detection
```

2. 创建虚拟环境（推荐）：
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

## 使用方法

1. 确保摄像头已连接并可用
2. 运行主程序：
```bash
python main.py
```

3. 程序会自动：
   - 启动摄像头
   - 加载YOLOv8模型
   - 开始实时物体检测
   - 在窗口中显示检测结果
   - 在控制台输出检测信息

4. 按'q'键退出程序

## 检测的物体类别

程序可以检测以下80种物体：
- 人物、动物（人、猫、狗、鸟等）
- 交通工具（汽车、自行车、飞机、船等）
- 日常用品（手机、笔记本电脑、杯子等）
- 家具（椅子、桌子、床等）
- 食物（苹果、披萨、蛋糕等）
- 等等...

## 技术架构

- **YOLOv8**: 最新的YOLO物体检测算法
- **Ultralytics**: 简化YOLO使用的Python库
- **OpenCV**: 计算机视觉和图像处理库
- **PyTorch**: 深度学习框架

## 性能优化建议

- 使用GPU加速（如果可用）
- 调整摄像头分辨率
- 使用更轻量的YOLO模型（如yolov8n.pt）

## 故障排除

### 常见问题

1. **摄像头无法访问**
   - 检查摄像头权限
   - 确保摄像头未被其他程序占用

2. **模型下载失败**
   - 检查网络连接
   - 手动下载模型文件到项目目录

3. **性能较慢**
   - 降低摄像头分辨率
   - 使用GPU加速
   - 选择更轻量的模型

## 参考资料

- [YOLOv8官方文档](https://docs.ultralytics.com/)
- [OpenCV官方文档](https://docs.opencv.org/)
- [实时物体检测教程](https://dipankarmedh1.medium.com/real-time-object-detection-with-yolo-and-webcam-enhancing-your-computer-vision-skills-861b97c78993)

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！