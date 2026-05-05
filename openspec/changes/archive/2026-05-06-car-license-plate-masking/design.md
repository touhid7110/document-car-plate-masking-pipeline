## Context

Documents such as police reports, insurance claims, and logistics records embed photographs of vehicles. These images contain readable license plates that must be redacted before the documents are shared externally. The pipeline must handle the four most common document formats (PDF, DOCX, PNG, JPG), run fully locally without a cloud dependency, and produce audit evidence for compliance review.

The repository is greenfield — no existing detection or masking code exists.

## Goals / Non-Goals

**Goals:**
- Extract every page of a document as a raster image at sufficient DPI for reliable detection
- Run a two-stage YOLO detection pipeline: car detector on the full page, plate detector only on car crops
- Apply a user-selected mask (solid fill, Gaussian blur, pixelation) over each plate region
- Reconstruct the redacted document in its original format
- Emit a structured JSON audit log per run
- Expose a Streamlit UI for interactive use and a Typer CLI for batch use

**Non-Goals:**
- OCR or reading plate text
- Real-time video or webcam streams
- Cloud upload or remote model inference
- Fine-tuning or retraining either YOLO model

## Decisions

### D1 — Two-stage detection over single-stage full-page plate detection

Run YOLOv8 car detection on the full page first, then run the plate detector only on each car crop.

**Rationale**: License plates are small relative to a full document page. Running the plate detector on a full-page image means the plate occupies very few pixels, reducing recall. Cropping to the car region before running the plate detector maximises the plate's relative size and accuracy.

**Alternative considered**: Run a single plate detector directly on the full page. Rejected because small object detection on high-resolution pages is unreliable without a specialised tile-based approach, which adds complexity.

### D2 — PyMuPDF for PDF rendering, python-docx + Pillow for DOCX

**Rationale**: PyMuPDF (fitz) provides fast, high-fidelity page rasterisation with a simple Python API. For DOCX, python-docx reads embedded images without requiring a full Office installation. Pillow handles PNG/JPG natively and is the common image interface across all formats.

**Alternative considered**: pdf2image (poppler wrapper). Rejected because it requires a separate poppler binary installation, adding a non-Python dependency.

### D3 — Coordinate remapping in pure Python (no external library)

Plate bounding boxes from the plate detector are in crop-relative pixel coordinates. They are remapped to full-page space by adding the crop offset: `page_x = crop_x_offset + plate_x`, `page_y = crop_y_offset + plate_y`.

**Rationale**: The transformation is a simple translation — no scaling needed because the crop is taken at the same DPI as the page image.

### D4 — Masking implemented with OpenCV

Solid fill: `cv2.rectangle`. Gaussian blur: extract ROI, apply `cv2.GaussianBlur`, paste back. Pixelation: downsample ROI then upsample to original size.

**Rationale**: OpenCV provides all three operations efficiently and is already a transitive dependency of Ultralytics.

### D5 — Document reconstruction approach by format

- **PNG/JPG**: In-place — apply masks directly to the loaded image array and save.
- **PDF**: For each page with detections, render the page to an image, apply masks, then create a new PDF with the masked pages replacing the originals using PyMuPDF's image insertion.
- **DOCX**: Locate the embedded image bytes for each page image, apply masks with OpenCV/Pillow, write back the modified image bytes to the DOCX zip archive via python-docx.

**Trade-off**: PDF reconstruction converts masked pages to raster images embedded in the output PDF. Text layers on those pages will be lost. This is acceptable for a redaction tool where the primary goal is visual masking.

### D6 — Audit log as a single JSON file per run

Each run appends (or creates) `<output_dir>/audit_<timestamp>.json` containing an array of per-document records, each with per-page detection entries.

**Rationale**: A single file per run is easy to ingest by downstream compliance tools. Per-document files would scatter evidence across the filesystem.

### D7 — Streamlit UI for interactive use, Typer CLI for batch use

Both share the same core pipeline module so logic is not duplicated.

## Risks / Trade-offs

- [PDF text layer loss] → Document this clearly in the UI and CLI output. Offer a "page range" option in a future iteration to limit conversion to pages with detections only.
- [DOCX images stored as relationships, not sequential pages] → The ingestion module treats each embedded image as a separate "page". Documents where the same physical car appears across multiple image embeds may generate duplicate detections — the audit log records each independently.
- [Car detector misses vehicles in unusual orientations or heavy crops] → Confidence threshold is user-configurable; lower values increase recall at the cost of false positives. Default car confidence: 0.4.
- [Fine-tuned plate model path must be provided by the user] → The pipeline raises a clear `FileNotFoundError` with an actionable message if `license_plate_detector.pt` is not found.
- [Large PDFs with many pages may be slow] → Pages are processed sequentially; parallelisation is a future improvement. DPI is capped at 150 by default to balance speed and detection accuracy.

## Open Questions

- Should the Streamlit UI support multi-document batch upload (multiple file widgets) or single-file only in v1? Current decision: single-file for v1; batch is CLI-only.
- What DPI should be used for PDF rasterisation? Default 150 DPI — revisit if detection accuracy on small plates proves insufficient.
