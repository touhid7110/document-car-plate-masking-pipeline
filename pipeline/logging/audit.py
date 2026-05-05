from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class AuditLog:
    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def add_page(
        self,
        doc_path: str | Path,
        page_index: int,
        car_count: int,
        detections: list[dict[str, Any]],
    ) -> None:
        doc_key = str(doc_path)
        for record in self._records:
            if record["document"] == doc_key:
                record["pages"].append(
                    {
                        "page_index": page_index,
                        "car_count": car_count,
                        "detections": detections,
                    }
                )
                return
        self._records.append(
            {
                "document": doc_key,
                "pages": [
                    {
                        "page_index": page_index,
                        "car_count": car_count,
                        "detections": detections,
                    }
                ],
            }
        )

    def total_detections(self) -> int:
        return sum(
            len(page["detections"])
            for record in self._records
            for page in record["pages"]
        )

    def write(
        self,
        output_dir: str | Path,
        masking_method: str,
        car_conf: float,
        plate_conf: float,
    ) -> Path:
        output_dir = Path(output_dir)
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.now(tz=timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        log_path = output_dir / f"audit_{timestamp}.json"

        existing: list[dict[str, Any]] = []
        if log_path.exists():
            with open(log_path, "r", encoding="utf-8") as f:
                existing = json.load(f)

        payload = {
            "run_metadata": {
                "timestamp": timestamp,
                "masking_method": masking_method,
                "car_confidence_threshold": car_conf,
                "plate_confidence_threshold": plate_conf,
                "document_count": len(self._records),
            },
            "documents": existing + self._records,
        }

        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

        return log_path
