from __future__ import annotations

from pathlib import Path

from PIL import Image

from .docx import ingest_docx
from .image import ingest_image
from .pdf import ingest_pdf

_SUPPORTED = {".pdf", ".docx", ".png", ".jpg", ".jpeg"}


def ingest(path: str | Path) -> list[Image.Image]:
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".pdf":
        return ingest_pdf(p)
    if ext == ".docx":
        return ingest_docx(p)
    if ext in {".png", ".jpg", ".jpeg"}:
        return ingest_image(p)
    raise ValueError(
        f"Unsupported file extension '{ext}'. Supported: {sorted(_SUPPORTED)}"
    )
