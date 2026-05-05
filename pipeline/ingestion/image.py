from __future__ import annotations

from pathlib import Path

from PIL import Image


def ingest_image(path: str | Path) -> list[Image.Image]:
    img = Image.open(str(path)).convert("RGB")
    return [img]
