from __future__ import annotations

import os
from pathlib import Path

import numpy as np

from .docx_export import export_docx
from .image_export import export_image
from .pdf_export import export_pdf


def export(
    original_path: str | Path,
    masked_pages: dict[int, np.ndarray],
    output_path: str | Path,
) -> None:
    os.makedirs(Path(output_path).parent, exist_ok=True)
    ext = Path(original_path).suffix.lower()
    if ext == ".pdf":
        export_pdf(original_path, masked_pages, output_path)
    elif ext == ".docx":
        export_docx(original_path, masked_pages, output_path)
    elif ext in {".png", ".jpg", ".jpeg"}:
        if masked_pages:
            export_image(next(iter(masked_pages.values())), output_path)
        else:
            import shutil
            shutil.copy2(str(original_path), str(output_path))
    else:
        raise ValueError(f"Cannot export unsupported format '{ext}'")
