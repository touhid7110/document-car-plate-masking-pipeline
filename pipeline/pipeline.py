from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from .detection.car_detector import CarDetector
from .detection.plate_detector import PlateDetector
from .export import export
from .ingestion import ingest
from .logging.audit import AuditLog
from .masking.masker import apply_mask


def _pil_to_numpy(img: Image.Image) -> np.ndarray:
    return np.array(img.convert("RGB"))


def run_pipeline(
    input_path: str | Path,
    output_path: str | Path,
    mask_method: str = "solid",
    car_conf: float = 0.4,
    plate_conf: float = 0.5,
    plate_model_path: str | Path = "models/license_plate_detector.pt",
) -> AuditLog:
    input_path = Path(input_path)
    output_path = Path(output_path)

    car_detector = CarDetector()
    plate_detector = PlateDetector(model_path=plate_model_path)
    audit = AuditLog()

    pages = ingest(input_path)
    masked_pages: dict[int, np.ndarray] = {}

    for page_index, page_img in enumerate(pages):
        page_array = _pil_to_numpy(page_img)
        car_boxes = car_detector.detect(page_img, conf_threshold=car_conf)

        # 8.2 — no cars on this page, log and move on
        if not car_boxes:
            audit.add_page(input_path, page_index, car_count=0, detections=[])
            continue

        page_detections: list[dict[str, Any]] = []
        page_has_masks = False

        for x1, y1, x2, y2, car_conf_score in car_boxes:
            crop = page_img.crop((x1, y1, x2, y2))
            plate_boxes = plate_detector.detect(
                crop, crop_offset=(x1, y1), conf_threshold=plate_conf
            )

            # 8.3 — car found but no plate, log car bbox with empty plate info
            if not plate_boxes:
                page_detections.append(
                    {
                        "car_bbox": [x1, y1, x2, y2],
                        "car_confidence": car_conf_score,
                        "plate_bbox": None,
                        "plate_confidence": None,
                        "masking_method": None,
                    }
                )
                continue

            for px1, py1, px2, py2, plate_conf_score in plate_boxes:
                page_array = apply_mask(page_array, (px1, py1, px2, py2), mask_method)
                page_has_masks = True
                page_detections.append(
                    {
                        "car_bbox": [x1, y1, x2, y2],
                        "car_confidence": car_conf_score,
                        "plate_bbox": [px1, py1, px2, py2],
                        "plate_confidence": plate_conf_score,
                        "masking_method": mask_method,
                    }
                )

        if page_has_masks:
            masked_pages[page_index] = page_array

        audit.add_page(
            input_path,
            page_index,
            car_count=len(car_boxes),
            detections=page_detections,
        )

    export(input_path, masked_pages, output_path)
    return audit
