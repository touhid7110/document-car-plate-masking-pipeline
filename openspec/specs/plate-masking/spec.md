## ADDED Requirements

### Requirement: Apply solid-fill mask over plate region
The system SHALL paint a filled opaque rectangle in a configurable colour (default black) over the plate bounding box when masking method is "solid".

#### Scenario: Solid mask applied
- **WHEN** masking method is "solid" and a plate bounding box is provided
- **THEN** all pixels within the bounding box in the output image are set to the fill colour and no original plate pixels remain visible

### Requirement: Apply Gaussian blur mask over plate region
The system SHALL extract the plate ROI, apply a Gaussian blur with a configurable kernel size (default 51×51), and paste the blurred region back when masking method is "blur".

#### Scenario: Blur mask applied
- **WHEN** masking method is "blur" and a plate bounding box is provided
- **THEN** the plate region in the output image is blurred and the surrounding image is unchanged

### Requirement: Apply pixelation mask over plate region
The system SHALL downsample the plate ROI to a small size (default 10×10 pixels) then upsample back to original dimensions using nearest-neighbour interpolation when masking method is "pixelate".

#### Scenario: Pixelation mask applied
- **WHEN** masking method is "pixelate" and a plate bounding box is provided
- **THEN** the plate region in the output image shows a blocky pixelated appearance with no legible characters

### Requirement: Reject unknown masking methods
The system SHALL raise a ValueError naming the unrecognised method when a masking method other than "solid", "blur", or "pixelate" is specified.

#### Scenario: Unknown masking method
- **WHEN** masking method "mosaic" is specified
- **THEN** the system raises ValueError listing the valid options

### Requirement: Handle out-of-bounds bounding boxes gracefully
The system SHALL clamp bounding box coordinates to the image dimensions before masking so that boxes that extend beyond the image edge do not raise an error.

#### Scenario: Bounding box extends beyond image edge
- **WHEN** a plate bounding box has x2 greater than the image width
- **THEN** x2 is clamped to the image width and masking completes without error
