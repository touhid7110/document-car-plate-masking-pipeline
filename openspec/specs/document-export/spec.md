## ADDED Requirements

### Requirement: Export redacted PNG or JPG in the original format
The system SHALL save the masked image array as a file in the same format (PNG or JPG) as the input, at the specified output path.

#### Scenario: PNG round-trip
- **WHEN** the input is a PNG and output path ends in .png
- **THEN** the saved file is a valid PNG with the masked pixels applied

### Requirement: Export redacted PDF with masked pages
The system SHALL produce an output PDF where pages containing detections have their content replaced by the masked raster image, and pages with no detections are copied unchanged.

#### Scenario: PDF with one masked page
- **WHEN** a two-page PDF is processed and only page 0 has plate detections
- **THEN** the output PDF has two pages, page 0 shows the masked image, and page 1 is visually identical to the original

#### Scenario: PDF with no detections
- **WHEN** a PDF is processed and no plates are detected on any page
- **THEN** the output PDF is structurally equivalent to the input PDF

### Requirement: Export redacted DOCX with masked embedded images
The system SHALL replace the bytes of each embedded image in the DOCX that was processed (i.e., contained detections) with the masked image bytes, and write the modified DOCX to the output path.

#### Scenario: DOCX with one masked image
- **WHEN** a DOCX with two embedded images is processed and only image 0 contains a plate
- **THEN** the output DOCX has image 0 masked and image 1 unchanged

### Requirement: Create output directory if it does not exist
The system SHALL create any missing intermediate directories in the output path before writing the output file.

#### Scenario: Output directory missing
- **WHEN** the output path specifies a directory that does not yet exist
- **THEN** the directory is created and the output file is written successfully
