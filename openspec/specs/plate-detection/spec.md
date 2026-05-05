## ADDED Requirements

### Requirement: Detect license plates within a car crop
The system SHALL run the fine-tuned plate detector (`license_plate_detector.pt`) on a car-crop image and return bounding boxes with confidence scores for all detected plates above a configurable threshold.

#### Scenario: Car crop containing a visible plate
- **WHEN** a car crop image with a clearly visible license plate is processed
- **THEN** the system returns at least one plate bounding box with a confidence score

#### Scenario: Car crop with no visible plate
- **WHEN** a car crop image where the plate is not visible is processed
- **THEN** the system returns an empty list without raising an error

### Requirement: Remap plate coordinates to full-page space
The system SHALL translate plate bounding boxes from crop-relative coordinates to full-page pixel coordinates by adding the crop's top-left offset (crop_x, crop_y) to each plate bounding box.

#### Scenario: Correct coordinate remapping
- **WHEN** a plate is detected at crop-relative (10, 20, 80, 40) in a crop whose top-left is at page coordinates (100, 200)
- **THEN** the remapped page-space bounding box is (110, 220, 180, 240)

### Requirement: Apply configurable confidence threshold for plate detection
The system SHALL filter plate detections by a user-supplied confidence threshold (default 0.5) independently of the car detection threshold.

#### Scenario: Plate detection below threshold is discarded
- **WHEN** a plate is detected with confidence 0.45 and plate threshold is set to 0.5
- **THEN** that plate detection does not appear in the returned list

### Requirement: Fail fast when plate model file is missing
The system SHALL raise a FileNotFoundError with an actionable message if the plate model file path does not exist at startup.

#### Scenario: Missing model file
- **WHEN** the configured plate model path does not exist on disk
- **THEN** the system raises FileNotFoundError naming the missing path and suggesting where to place the file
