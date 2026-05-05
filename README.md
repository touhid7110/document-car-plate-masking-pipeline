# Document License Plate Masking Pipeline

An end-to-end document redaction tool that automatically detects and masks vehicle license plates embedded in PDFs, Word documents, and images — with a Streamlit web UI and a batch CLI.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![YOLOv8](https://img.shields.io/badge/Detection-YOLOv8-purple)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red?logo=streamlit)
![OpenCV](https://img.shields.io/badge/Masking-OpenCV-green?logo=opencv)

---

## How It Works

The pipeline uses a **two-stage YOLO detection approach** to maximise accuracy on small plate regions:

```
Document (PDF / DOCX / PNG / JPG)
        │
        ▼
  Page Extraction          ← PyMuPDF / python-docx / Pillow
        │
        ▼
  Car Detection (YOLOv8n)  ← Full-page image, COCO-pretrained
        │  crops each car region
        ▼
  Plate Detection           ← Fine-tuned YOLOv8 on car crops only
        │  remaps coordinates back to page space
        ▼
  Masking (OpenCV)          ← Solid fill / Gaussian blur / Pixelation
        │
        ▼
  Redacted Document + JSON Audit Log
```

Running the plate detector on car crops (not the full page) means the plate occupies a much larger fraction of the input image, dramatically improving recall on small or distant plates.

---

## Features

- **Multi-format support** — PDF, DOCX, PNG, JPG/JPEG
- **Three masking modes** — solid black fill, Gaussian blur, or pixelation
- **Independent confidence thresholds** — tune car and plate detection separately
- **JSON audit log** — every detection recorded with page index, bounding boxes, confidence scores, and masking method
- **Streamlit UI** — upload, configure, preview side-by-side, and download the redacted file
- **Batch CLI** — process multiple documents in one command

---

## Demo

| Original | Redacted (solid) | Redacted (blur) |
|----------|-----------------|-----------------|
| ![original](https://via.placeholder.com/300x200?text=Original) | ![solid](https://via.placeholder.com/300x200?text=Solid+Mask) | ![blur](https://via.placeholder.com/300x200?text=Gaussian+Blur) |

> Replace the placeholder images above with real screenshots once you have processed a sample document.

---

## Project Structure

```
document-car-plate-masking-pipeline/
│
├── app.py                      # Streamlit web UI
├── cli.py                      # Typer batch CLI
├── requirements.txt
│
├── pipeline/
│   ├── pipeline.py             # Orchestrator — wires all stages together
│   ├── ingestion/
│   │   ├── pdf.py              # PyMuPDF page → PIL Image
│   │   ├── docx.py             # python-docx embedded image extraction
│   │   └── image.py            # Pillow PNG/JPG loader
│   ├── detection/
│   │   ├── car_detector.py     # YOLOv8 vehicle detector (COCO)
│   │   └── plate_detector.py   # Fine-tuned plate detector + coordinate remap
│   ├── masking/
│   │   └── masker.py           # solid / blur / pixelate via OpenCV
│   ├── export/
│   │   ├── pdf_export.py       # Reconstruct redacted PDF
│   │   ├── docx_export.py      # Replace DOCX embedded image bytes
│   │   └── image_export.py     # Save redacted PNG/JPG
│   └── logging/
│       └── audit.py            # AuditLog — JSON audit trail
│
├── models/
│   └── README.md               # Instructions for placing model weights
│
└── tests/
    ├── test_car_detector.py
    └── test_plate_detector.py
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/document-car-plate-masking-pipeline.git
cd document-car-plate-masking-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Place the model weights

The car detector (`yolov8n.pt`) is downloaded automatically by Ultralytics on first run.

The **plate detector** must be placed manually:

```
models/license_plate_detector.pt
```

You can train your own using [Ultralytics YOLOv8](https://docs.ultralytics.com) on a license plate dataset (e.g. [License Plate Recognition Dataset on Roboflow](https://universe.roboflow.com)).

---

## Usage

### Streamlit UI

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

1. Upload a PDF, DOCX, PNG, or JPG
2. Choose a masking method and adjust confidence sliders in the sidebar
3. Click **Process**
4. Preview the original vs. redacted document side-by-side
5. Download the redacted file

### Batch CLI

```bash
python cli.py document1.pdf document2.pdf \
    --output-dir ./output \
    --mask blur \
    --car-conf 0.4 \
    --plate-conf 0.5 \
    --plate-model models/license_plate_detector.pt
```

| Option | Default | Description |
|--------|---------|-------------|
| `--output-dir` | `./output` | Directory for redacted files and audit log |
| `--mask` | `solid` | Masking method: `solid`, `blur`, `pixelate` |
| `--car-conf` | `0.4` | Car detection confidence threshold (0.1–1.0) |
| `--plate-conf` | `0.5` | Plate detection confidence threshold (0.1–1.0) |
| `--plate-model` | `models/license_plate_detector.pt` | Path to fine-tuned plate detector weights |

---

## Audit Log

Every run produces a JSON audit log at `<output-dir>/audit_<timestamp>.json`:

```json
{
  "run_metadata": {
    "timestamp": "20240506T120000Z",
    "masking_method": "blur",
    "car_confidence_threshold": 0.4,
    "plate_confidence_threshold": 0.5,
    "document_count": 1
  },
  "documents": [
    {
      "document": "invoice.pdf",
      "pages": [
        {
          "page_index": 0,
          "car_count": 2,
          "detections": [
            {
              "car_bbox": [120, 80, 640, 420],
              "car_confidence": 0.91,
              "plate_bbox": [310, 370, 520, 410],
              "plate_confidence": 0.87,
              "masking_method": "blur"
            }
          ]
        }
      ]
    }
  ]
}
```

---

## Tech Stack

| Component | Library |
|-----------|---------|
| Object detection | [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) |
| PDF processing | [PyMuPDF (fitz)](https://pymupdf.readthedocs.io) |
| DOCX processing | [python-docx](https://python-docx.readthedocs.io) |
| Image handling | [Pillow](https://pillow.readthedocs.io) |
| Masking | [OpenCV](https://opencv.org) |
| Web UI | [Streamlit](https://streamlit.io) |
| CLI | [Typer](https://typer.tiangolo.com) |

---

## Running Tests

```bash
pytest tests/
```

---

## License

MIT
