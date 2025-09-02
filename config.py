"""
YOLOv8 实时物体检测配置文件
"""

# YOLO模型配置
YOLO_CONFIG = {
    "model_path": "yolov8n.pt",  # 模型文件路径
    "confidence_threshold": 0.5,  # 置信度阈值
    "iou_threshold": 0.45,       # IoU阈值
    "max_det": 50,               # 最大检测数量
}

# 摄像头配置
CAMERA_CONFIG = {
    "device_id": 0,              # 摄像头设备ID
    "width": 640,                # 视频宽度
    "height": 480,               # 视频高度
    "fps": 30,                   # 帧率
}

# 显示配置
DISPLAY_CONFIG = {
    "window_name": "YOLO实时物体检测",
    "font_scale": 1.0,           # 字体大小
    "font_thickness": 2,         # 字体粗细
    "bbox_thickness": 3,         # 边界框粗细
    "bbox_color": (255, 0, 255), # 边界框颜色 (BGR)
    "text_color": (255, 0, 0),   # 文字颜色 (BGR)
}

# 物体类别配置
CLASS_NAMES = [
    "person", "bicycle", "car", "motorbike", "aeroplane", "bus", "train", "truck", "boat",
    "traffic light", "fire hydrant", "stop sign", "parking meter", "bench", "bird", "cat",
    "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella",
    "handbag", "tie", "suitcase", "frisbee", "skis", "snowboard", "sports ball", "kite", "baseball bat",
    "baseball glove", "skateboard", "surfboard", "tennis racket", "bottle", "wine glass", "cup",
    "fork", "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange", "broccoli",
    "carrot", "hot dog", "pizza", "donut", "cake", "chair", "sofa", "pottedplant", "bed",
    "diningtable", "toilet", "tvmonitor", "laptop", "mouse", "remote", "keyboard", "cell phone",
    "microwave", "oven", "toaster", "sink", "refrigerator", "book", "clock", "vase", "scissors",
    "teddy bear", "hair drier", "toothbrush"
]

# 性能配置
PERFORMANCE_CONFIG = {
    "use_gpu": True,             # 是否使用GPU
    "half_precision": False,     # 是否使用半精度
    "optimize": True,            # 是否启用优化
}

# 日志配置
LOGGING_CONFIG = {
    "level": "INFO",             # 日志级别
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "console_output": True,      # 是否输出到控制台
    "file_output": False,        # 是否输出到文件
    "log_file": "detection.log", # 日志文件路径
}
