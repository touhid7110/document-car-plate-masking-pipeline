## ADDED Requirements

### Requirement: Detect vehicles on a full-page image
The system SHALL run a YOLOv8 model (COCO-pretrained, classes: car, truck, bus, motorcycle) on a full-page image and return bounding boxes with confidence scores for all detected vehicles above a configurable threshold.

#### Scenario: Page with multiple vehicles
- **WHEN** a page image containing two cars is processed
- **THEN** the system returns at least one bounding box per clearly visible car above the confidence threshold

#### Scenario: Page with no vehicles
- **WHEN** a page image containing no vehicles is processed
- **THEN** the system returns an empty list without raising an error

### Requirement: Apply configurable confidence threshold for car detection
The system SHALL filter car detections by a user-supplied confidence threshold (default 0.4) and discard any detection below it.

#### Scenario: Detection below threshold is discarded
- **WHEN** a vehicle is detected with confidence 0.35 and threshold is set to 0.4
- **THEN** that detection does not appear in the returned bounding box list

#### Scenario: Detection at or above threshold is kept
- **WHEN** a vehicle is detected with confidence 0.4 and threshold is set to 0.4
- **THEN** that detection appears in the returned bounding box list

### Requirement: Return bounding boxes in pixel coordinates
The system SHALL return bounding boxes as (x1, y1, x2, y2) integer pixel tuples in the coordinate space of the input image.

#### Scenario: Bounding box coordinates are integers within image bounds
- **WHEN** car detection runs on a 1920×1080 image
- **THEN** all returned bounding box coordinates are integers with x values in [0, 1920] and y values in [0, 1080]
