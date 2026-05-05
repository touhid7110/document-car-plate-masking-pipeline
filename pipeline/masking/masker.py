from __future__ import annotations

import cv2
import numpy as np

_VALID_METHODS = {"solid", "blur", "pixelate"}


def _clamp_bbox(
    bbox: tuple[int, int, int, int], h: int, w: int
) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = bbox
    return (
        max(0, min(x1, w)),
        max(0, min(y1, h)),
        max(0, min(x2, w)),
        max(0, min(y2, h)),
    )


def apply_mask(
    image: np.ndarray,
    bbox: tuple[int, int, int, int],
    method: str,
) -> np.ndarray:
    if method not in _VALID_METHODS:
        raise ValueError(
            f"Unknown masking method '{method}'. Valid options: {sorted(_VALID_METHODS)}"
        )

    h, w = image.shape[:2]
    x1, y1, x2, y2 = _clamp_bbox(bbox, h, w)

    if x1 >= x2 or y1 >= y2:
        return image

    out = image.copy()

    if method == "solid":
        cv2.rectangle(out, (x1, y1), (x2, y2), (0, 0, 0), thickness=-1)

    elif method == "blur":
        roi = out[y1:y2, x1:x2]
        blurred = cv2.GaussianBlur(roi, (51, 51), 0)
        out[y1:y2, x1:x2] = blurred

    elif method == "pixelate":
        roi = out[y1:y2, x1:x2]
        rh, rw = roi.shape[:2]
        small = cv2.resize(roi, (10, 10), interpolation=cv2.INTER_AREA)
        pixelated = cv2.resize(small, (rw, rh), interpolation=cv2.INTER_NEAREST)
        out[y1:y2, x1:x2] = pixelated

    return out
