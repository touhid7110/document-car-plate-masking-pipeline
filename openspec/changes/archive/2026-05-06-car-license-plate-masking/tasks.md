## 1. Project Setup

- [x] 1.1 Create package directory structure: `pipeline/`, `pipeline/ingestion/`, `pipeline/detection/`, `pipeline/masking/`, `pipeline/export/`, `pipeline/logging/`
- [x] 1.2 Create `requirements.txt` with all dependencies: ultralytics, pymupdf, python-docx, Pillow, opencv-python, typer, streamlit
- [x] 1.3 Create `pipeline/__init__.py` and stub `__init__.py` files for each sub-package
- [x] 1.4 Create `models/` directory and add a README note that `license_plate_detector.pt` must be placed here

## 2. Document Ingestion Module

- [x] 2.1 Implement `pipeline/ingestion/pdf.py`: `ingest_pdf(path, dpi=150) -> list[PIL.Image]` using PyMuPDF
- [x] 2.2 Implement `pipeline/ingestion/docx.py`: `ingest_docx(path) -> list[PIL.Image]` extracting embedded images via python-docx
- [x] 2.3 Implement `pipeline/ingestion/image.py`: `ingest_image(path) -> list[PIL.Image]` for PNG/JPG
- [x] 2.4 Implement `pipeline/ingestion/__init__.py`: `ingest(path) -> list[PIL.Image]` dispatcher that calls the correct loader based on extension and raises ValueError for unsupported types

## 3. Car Detection Module

- [x] 3.1 Implement `pipeline/detection/car_detector.py`: `CarDetector` class that loads a YOLOv8n/m model (COCO) and exposes `detect(image, conf_threshold) -> list[tuple[int,int,int,int,float]]` returning (x1,y1,x2,y2,conf) for vehicle classes
- [x] 3.2 Filter COCO classes to vehicle types only (car=2, motorcycle=3, bus=5, truck=7)
- [x] 3.3 Write unit test with a blank image to verify empty-list return without error

## 4. Plate Detection Module

- [x] 4.1 Implement `pipeline/detection/plate_detector.py`: `PlateDetector` class that loads `license_plate_detector.pt` on init and raises `FileNotFoundError` with helpful message if the file is missing
- [x] 4.2 Implement `PlateDetector.detect(crop_image, crop_offset, conf_threshold) -> list[tuple[int,int,int,int,float]]` that runs detection on the crop and remaps coordinates by adding `crop_offset = (x1_car, y1_car)`
- [x] 4.3 Write unit test verifying coordinate remapping arithmetic

## 5. Masking Module

- [x] 5.1 Implement `pipeline/masking/masker.py`: `apply_mask(image_array, bbox, method) -> np.ndarray` supporting "solid", "blur", "pixelate"
- [x] 5.2 Implement solid fill using `cv2.rectangle` with black fill
- [x] 5.3 Implement Gaussian blur: extract ROI, `cv2.GaussianBlur(roi, (51,51), 0)`, paste back
- [x] 5.4 Implement pixelation: downsample ROI to 10×10 with `cv2.resize` (INTER_AREA), upsample back with `cv2.resize` (INTER_NEAREST)
- [x] 5.5 Add bounding box clamping to image dimensions before all mask operations
- [x] 5.6 Raise `ValueError` for unrecognised masking method names

## 6. Document Export Module

- [x] 6.1 Implement `pipeline/export/image_export.py`: `export_image(image_array, output_path)` saving as PNG or JPG based on output extension
- [x] 6.2 Implement `pipeline/export/pdf_export.py`: `export_pdf(original_path, masked_pages, output_path)` where `masked_pages` is a dict of `{page_index: np.ndarray}`; non-masked pages are copied from the original
- [x] 6.3 Implement `pipeline/export/docx_export.py`: `export_docx(original_path, masked_images, output_path)` replacing embedded image bytes at specified indices
- [x] 6.4 Implement `pipeline/export/__init__.py`: `export(original_path, masked_pages, output_path)` dispatcher
- [x] 6.5 Ensure output directory is created with `os.makedirs(exist_ok=True)` before writing

## 7. Audit Logging Module

- [x] 7.1 Implement `pipeline/logging/audit.py`: `AuditLog` class that accumulates detection records in memory during a run
- [x] 7.2 Implement `AuditLog.add_page(doc_path, page_index, car_count, detections)` where `detections` is a list of detection dicts
- [x] 7.3 Implement `AuditLog.write(output_dir, masking_method, car_conf, plate_conf)` that serialises to `audit_<timestamp>.json`; if the file exists, load and append rather than overwrite
- [x] 7.4 Define the detection dict schema matching the spec: `car_bbox`, `car_confidence`, `plate_bbox`, `plate_confidence`, `masking_method`

## 8. Core Pipeline Orchestrator

- [x] 8.1 Implement `pipeline/pipeline.py`: `run_pipeline(input_path, output_path, mask_method, car_conf, plate_conf, plate_model_path) -> AuditLog` that wires ingestion → car detection → plate detection → masking → export → audit
- [x] 8.2 Handle the case where a page has zero car detections: skip plate detection for that page, log page with empty detections
- [x] 8.3 Handle the case where a car crop yields zero plate detections: skip masking for that car, still log the car bbox with empty plate info

## 9. Batch CLI

- [x] 9.1 Implement `cli.py` using Typer with positional `input_files` (variadic), `--output-dir`, `--mask`, `--car-conf`, `--plate-conf`, `--plate-model` options and their defaults
- [x] 9.2 Loop over input files, call `run_pipeline` for each, print per-document start/complete lines with page count and detection count
- [x] 9.3 Catch exceptions per document, log the error, set a `had_errors` flag, and exit with code 1 at the end if any document failed
- [x] 9.4 Call `AuditLog.write` after processing all documents

## 10. Streamlit UI

- [x] 10.1 Create `app.py` with page title, file uploader restricted to pdf/docx/png/jpg
- [x] 10.2 Add masking method selectbox with options ["solid", "blur", "pixelate"]
- [x] 10.3 Add car confidence and plate confidence sliders (range 0.1–1.0, defaults 0.4 and 0.5)
- [x] 10.4 Add "Process" button; show warning if no file uploaded; show spinner during processing
- [x] 10.5 Save uploaded file to a temp directory, invoke `run_pipeline`, load the redacted output
- [x] 10.6 Display original and redacted first-page images in a two-column layout using `st.image`
- [x] 10.7 Add `st.download_button` delivering the redacted output file in its original format
- [x] 10.8 Display a summary of detections found (total plates masked) below the preview

## 11. Integration Testing & Validation

- [x] 11.1 Test pipeline end-to-end with a sample PDF containing car images — verify output has plates masked and audit log is written
- [x] 11.2 Test with a document containing no cars — verify no error and audit log records zero detections
- [x] 11.3 Test CLI batch mode with two input files — verify both outputs are created and audit log has two document records
- [x] 11.4 Test Streamlit UI manually: upload a PDF, select blur, click Process, verify preview and download work
