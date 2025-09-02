#!/usr/bin/env python3
"""
YOLOv8 实时物体检测自动安装脚本
"""

import subprocess
import sys
import os

def run_command(command, description):
    """运行命令并显示结果"""
    print(f"\n{description}...")
    print(f"执行命令: {command}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description}成功")
        if result.stdout:
            print(f"输出: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description}失败")
        print(f"错误: {e.stderr}")
        return False

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"✗ Python版本过低: {version.major}.{version.minor}")
        print("需要Python 3.8或更高版本")
        return False
    print(f"✓ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """安装依赖包"""
    print("\n开始安装依赖包...")
    
    # 升级pip
    if not run_command("python -m pip install --upgrade pip", "升级pip"):
        return False
    
    # 安装依赖
    if not run_command("pip install -r requirements.txt", "安装项目依赖"):
        return False
    
    return True

def download_yolo_model():
    """下载YOLO模型"""
    print("\n检查YOLO模型...")
    
    try:
        from ultralytics import YOLO
        print("正在下载YOLOv8n模型（首次运行需要下载）...")
        model = YOLO("yolov8n.pt")
        print("✓ YOLO模型下载完成")
        return True
    except Exception as e:
        print(f"✗ YOLO模型下载失败: {e}")
        print("请检查网络连接或手动下载模型文件")
        return False

def create_virtual_environment():
    """创建虚拟环境"""
    print("\n创建虚拟环境...")
    
    if os.path.exists("venv"):
        print("虚拟环境已存在")
        return True
    
    if not run_command("python -m venv venv", "创建虚拟环境"):
        return False
    
    print("\n虚拟环境创建成功！")
    print("请激活虚拟环境:")
    if sys.platform == "win32":
        print("  venv\\Scripts\\activate")
    else:
        print("  source venv/bin/activate")
    
    return True

def main():
    """主函数"""
    print("=" * 60)
    print("YOLOv8 实时物体检测 - 自动安装脚本")
    print("=" * 60)
    
    # 检查Python版本
    if not check_python_version():
        sys.exit(1)
    
    # 创建虚拟环境
    create_virtual_environment()
    
    # 安装依赖
    if not install_dependencies():
        print("\n依赖安装失败，请检查错误信息")
        sys.exit(1)
    
    # 下载YOLO模型
    if not download_yolo_model():
        print("\n模型下载失败，但程序仍可运行")
    
    print("\n" + "=" * 60)
    print("安装完成！")
    print("=" * 60)
    print("\n使用方法:")
    print("1. 激活虚拟环境:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("2. 运行程序:")
    print("   python run.py")
    print("\n或者直接运行:")
    print("   python main.py")
    
    print("\n提示:")
    print("- 确保摄像头已连接")
    print("- 按 'q' 键退出程序")
    print("- 首次运行可能需要下载模型文件")

if __name__ == "__main__":
    main()
