#!/usr/bin/env python3
"""
YOLOv8 实时物体检测启动脚本
"""

import sys
import os

def check_dependencies():
    """检查必要的依赖是否已安装"""
    try:
        import cv2
        print("✓ OpenCV 已安装")
    except ImportError:
        print("✗ OpenCV 未安装，请运行: pip install opencv-python")
        return False
    
    try:
        import ultralytics
        print("✓ Ultralytics 已安装")
    except ImportError:
        print("✗ Ultralytics 未安装，请运行: pip install ultralytics")
        return False
    
    try:
        import torch
        print("✓ PyTorch 已安装")
    except ImportError:
        print("✗ PyTorch 未安装，请运行: pip install torch torchvision")
        return False
    
    return True

def check_camera():
    """检查摄像头是否可用"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("✗ 无法访问摄像头，请检查摄像头连接和权限")
            return False
        cap.release()
        print("✓ 摄像头检查通过")
        return True
    except Exception as e:
        print(f"✗ 摄像头检查失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("YOLOv8 实时物体检测系统")
    print("=" * 50)
    
    # 检查依赖
    print("\n1. 检查依赖...")
    if not check_dependencies():
        print("\n请先安装所有依赖，然后重新运行程序")
        print("运行命令: pip install -r requirements.txt")
        sys.exit(1)
    
    # 检查摄像头
    print("\n2. 检查摄像头...")
    if not check_camera():
        print("\n摄像头检查失败，请检查设备连接")
        sys.exit(1)
    
    print("\n3. 启动物体检测...")
    print("提示: 按 'q' 键退出程序")
    print("-" * 50)
    
    try:
        # 导入并运行主程序
        from main import main as run_detection
        run_detection()
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        print(f"\n程序运行出错: {e}")
        print("请检查错误信息并重试")
    finally:
        print("\n程序已退出")

if __name__ == "__main__":
    main()
