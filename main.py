from ultralytics import YOLO
import cv2
import math

def main():
    # 启动webcam
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)  # 设置宽度
    cap.set(4, 480)  # 设置高度
    
    # 加载YOLO模型
    model = YOLO("yolov8n.pt")  # 使用YOLOv8 nano模型
    
    # 物体类别名称
    classNames = ["person", "bicycle", "car", "motorbike", "aeroplane", "bus", "train", "truck", "boat",
                  "traffic light", "fire hydrant", "stop sign", "parking meter", "bench", "bird", "cat",
                  "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella",
                  "handbag", "tie", "suitcase", "frisbee", "skis", "snowboard", "sports ball", "kite", "baseball bat",
                  "baseball glove", "skateboard", "surfboard", "tennis racket", "bottle", "wine glass", "cup",
                  "fork", "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange", "broccoli",
                  "carrot", "hot dog", "pizza", "donut", "cake", "chair", "sofa", "pottedplant", "bed",
                  "diningtable", "toilet", "tvmonitor", "laptop", "mouse", "remote", "keyboard", "cell phone",
                  "microwave", "oven", "toaster", "sink", "refrigerator", "book", "clock", "vase", "scissors",
                  "teddy bear", "hair drier", "toothbrush"]
    
    print("实时物体检测已启动！按 'q' 键退出")
    print("检测到的物体将显示在控制台中")
    
    while True:
        success, img = cap.read()
        if not success:
            print("无法读取摄像头画面")
            break
            
        # 使用YOLO进行物体检测
        results = model(img, stream=True)
        
        # 处理检测结果
        for r in results:
            boxes = r.boxes
            
            for box in boxes:
                # 边界框坐标
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
                # 在图像上绘制边界框
                cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
                
                # 置信度
                confidence = math.ceil((box.conf[0] * 100)) / 100
                
                # 类别名称
                cls = int(box.cls[0])
                class_name = classNames[cls]
                
                # 在控制台输出检测结果
                print(f"检测到: {class_name}, 置信度: {confidence:.2f}")
                
                # 在图像上显示类别名称和置信度
                org = [x1, y1]
                font = cv2.FONT_HERSHEY_SIMPLEX
                fontScale = 1
                color = (255, 0, 0)
                thickness = 2
                
                # 显示类别名称
                cv2.putText(img, f"{class_name} {confidence:.2f}", 
                           org, font, fontScale, color, thickness)
        
        # 显示图像
        cv2.imshow('YOLO实时物体检测', img)
        
        # 按'q'键退出
        if cv2.waitKey(1) == ord('q'):
            break
    
    # 释放资源
    cap.release()
    cv2.destroyAllWindows()
    print("程序已退出")

if __name__ == "__main__":
    main()
