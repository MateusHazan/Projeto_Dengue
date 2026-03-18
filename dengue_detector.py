from ultralytics import YOLO

model = YOLO("yolov8m.pt")  # m é melhor que s

model.train(
    data="data.yaml",
    epochs=100,
    imgsz=640,
    batch=8,
    conf=0.5,
    iou=0.6,
    patience=30
)

