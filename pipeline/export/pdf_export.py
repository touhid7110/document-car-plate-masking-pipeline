from __future__ import annotations

import os
from pathlib import Path

import numpy as np


def export_pdf(
    original_path: str | Path,
    masked_pages: dict[int, np.ndarray],
    output_path: str | Path,
) -> None:
    import fitz

    os.makedirs(Path(output_path).parent, exist_ok=True)
    src = fitz.open(str(original_path))
    out_doc = fitz.open()

    for page_index in range(len(src)):
        if page_index in masked_pages:
            img_array = masked_pages[page_index]
            # Encode to PNG bytes in memory
            import cv2
            import io
            _, buf = cv2.imencode(".png", cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR))
            img_bytes = buf.tobytes()

            src_page = src[page_index]
            rect = src_page.rect
            new_page = out_doc.new_page(width=rect.width, height=rect.height)
            new_page.insert_image(rect, stream=img_bytes)
        else:
            out_doc.insert_pdf(src, from_page=page_index, to_page=page_index)

    out_doc.save(str(output_path))
    out_doc.close()
    src.close()
