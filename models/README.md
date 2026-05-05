# Models

Place the fine-tuned license plate detector weights here:

```
models/license_plate_detector.pt
```

The file `license_plate_detector.pt` is required for plate detection.
The pipeline will raise a `FileNotFoundError` with an actionable message if it is missing.

The car detector uses `yolov8n.pt` (COCO-pretrained), which Ultralytics downloads
automatically on first run if not already cached.
