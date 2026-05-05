from __future__ import annotations

import numpy as np
from PIL import Image

# COCO class IDs for vehicles
_VEHICLE_CLASSES = {2, 3, 5, 7}  # car, motorcycle, bus, truck


class CarDetector:
    def __init__(self, model_name: str = "yolov8n.pt") -> None:
        from ultralytics import YOLO

        self._model = YOLO(model_name)

    def detect(
        self, image: Image.Image | np.ndarray, conf_threshold: float = 0.4
    ) -> list[tuple[int, int, int, int, float]]:
        results = self._model(image, verbose=False)[0]
        boxes = results.boxes
        detections: list[tuple[int, int, int, int, float]] = []
        if boxes is None:
            return detections
        for box in boxes:
            cls_id = int(box.cls[0])
            if cls_id not in _VEHICLE_CLASSES:
                continue
            conf = float(box.conf[0])
            if conf < conf_threshold:
                continue
            x1, y1, x2, y2 = (int(v) for v in box.xyxy[0])
            detections.append((x1, y1, x2, y2, conf))
        return detections
