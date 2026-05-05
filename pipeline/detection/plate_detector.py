from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


class PlateDetector:
    def __init__(self, model_path: str | Path = "models/license_plate_detector.pt") -> None:
        from ultralytics import YOLO

        p = Path(model_path)
        if not p.exists():
            raise FileNotFoundError(
                f"Plate detector model not found at '{p.resolve()}'. "
                f"Place 'license_plate_detector.pt' at that path and retry."
            )
        self._model = YOLO(str(p))

    def detect(
        self,
        crop_image: Image.Image | np.ndarray,
        crop_offset: tuple[int, int],
        conf_threshold: float = 0.5,
    ) -> list[tuple[int, int, int, int, float]]:
        results = self._model(crop_image, verbose=False)[0]
        boxes = results.boxes
        detections: list[tuple[int, int, int, int, float]] = []
        if boxes is None:
            return detections
        ox, oy = crop_offset
        for box in boxes:
            conf = float(box.conf[0])
            if conf < conf_threshold:
                continue
            x1, y1, x2, y2 = (int(v) for v in box.xyxy[0])
            detections.append((ox + x1, oy + y1, ox + x2, oy + y2, conf))
        return detections
