## Why

Documents containing images of vehicles — such as reports, invoices, and evidence files — frequently expose license plates, creating privacy and compliance risks. This pipeline automates redaction of plate regions from PDFs, DOCX files, and standalone images so that sensitive vehicle identifiers are masked before documents are shared or archived.

## What Changes

- New end-to-end document redaction pipeline (Python package) that accepts PDF, DOCX, PNG, and JPG inputs
- Two-stage YOLO detection: YOLOv8 car detector on full page → fine-tuned plate detector on car crops only
- Configurable masking options: solid fill, Gaussian blur, or pixelation applied over each detected plate
- Output includes the redacted document in the original format plus a JSON audit log per run
- Streamlit UI for uploading documents, selecting masking options, and previewing redacted output
- CLI entry-point (Typer) for batch processing multiple documents in a single invocation

## Capabilities

### New Capabilities

- `document-ingestion`: Extract pages from PDF/DOCX/image files as raster images for downstream processing
- `car-detection`: Run YOLOv8 car detection on full-page images and return vehicle bounding boxes with confidence scores
- `plate-detection`: Run fine-tuned plate detector on car-crop regions and remap coordinates to full-page space
- `plate-masking`: Apply solid, blur, or pixelation mask over detected plate regions using OpenCV
- `document-export`: Reconstruct and write the redacted document in the original input format
- `audit-logging`: Record per-page detection results (bounding boxes, confidence, masking method) to a JSON log
- `streamlit-ui`: Web UI for single-document upload, masking configuration, and redacted preview
- `batch-cli`: Typer CLI for processing multiple documents in one invocation with configurable thresholds

### Modified Capabilities

## Impact

- New Python package at the repository root with modules for each capability above
- Dependencies added: `ultralytics`, `pymupdf`, `python-docx`, `Pillow`, `opencv-python`, `typer`, `streamlit`
- Requires `license_plate_detector.pt` model file present at a configurable path (default: `models/license_plate_detector.pt`)
- No existing code is modified; this is a greenfield addition
