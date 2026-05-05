from __future__ import annotations

from pathlib import Path

from PIL import Image


def ingest_pdf(path: str | Path, dpi: int = 150) -> list[Image.Image]:
    import fitz  # PyMuPDF

    doc = fitz.open(str(path))
    images: list[Image.Image] = []
    matrix = fitz.Matrix(dpi / 72, dpi / 72)
    for page in doc:
        pixmap = page.get_pixmap(matrix=matrix, alpha=False)
        img = Image.frombytes("RGB", [pixmap.width, pixmap.height], pixmap.samples)
        images.append(img)
    doc.close()
    return images
