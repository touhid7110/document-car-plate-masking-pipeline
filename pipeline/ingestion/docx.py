from __future__ import annotations

import io
from pathlib import Path

from PIL import Image


def ingest_docx(path: str | Path) -> list[Image.Image]:
    from docx import Document

    doc = Document(str(path))
    images: list[Image.Image] = []
    for rel in doc.part.rels.values():
        if "image" in rel.reltype:
            img_data = rel.target_part.blob
            img = Image.open(io.BytesIO(img_data)).convert("RGB")
            images.append(img)
    return images
