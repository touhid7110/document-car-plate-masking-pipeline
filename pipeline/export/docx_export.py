from __future__ import annotations

import io
import os
from pathlib import Path

import numpy as np


def export_docx(
    original_path: str | Path,
    masked_images: dict[int, np.ndarray],
    output_path: str | Path,
) -> None:
    import cv2
    from docx import Document
    from docx.oxml.ns import qn

    os.makedirs(Path(output_path).parent, exist_ok=True)
    doc = Document(str(original_path))

    # Collect image relationships in document order
    image_rels = [
        rel
        for rel in doc.part.rels.values()
        if "image" in rel.reltype
    ]

    for idx, rel in enumerate(image_rels):
        if idx not in masked_images:
            continue
        img_array = masked_images[idx]
        _, buf = cv2.imencode(".png", cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR))
        rel.target_part._blob = buf.tobytes()

    doc.save(str(output_path))
