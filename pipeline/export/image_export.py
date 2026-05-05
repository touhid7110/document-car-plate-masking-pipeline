from __future__ import annotations

import os
from pathlib import Path

import cv2
import numpy as np


def export_image(image: np.ndarray, output_path: str | Path) -> None:
    p = Path(output_path)
    os.makedirs(p.parent, exist_ok=True)
    ext = p.suffix.lower()
    if ext in {".jpg", ".jpeg"}:
        cv2.imwrite(str(p), cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    else:
        cv2.imwrite(str(p), cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
