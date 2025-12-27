from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

VEHICLE_CLASSES = ["car", "motorbike", "bus", "truck"]

def detect_vehicles(frame):
    results = model(frame, conf=0.4, iou=0.5)[0]
    detections = []

    for box in results.boxes:
        cls_id = int(box.cls[0])
        cls_name = model.names[cls_id]

        if cls_name in VEHICLE_CLASSES:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            detections.append({
                "class": cls_name,
                "bbox": (x1, y1, x2, y2)
            })

    return detections
