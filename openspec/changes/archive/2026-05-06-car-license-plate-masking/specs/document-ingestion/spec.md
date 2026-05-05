## ADDED Requirements

### Requirement: Ingest PDF documents as page images
The system SHALL convert each page of a PDF file into a raster image (numpy array or PIL Image) at a configurable DPI (default 150).

#### Scenario: PDF with multiple pages
- **WHEN** a valid multi-page PDF is ingested
- **THEN** the system yields one image per page in page order with no pages skipped

#### Scenario: PDF with zero pages
- **WHEN** a PDF file contains no pages
- **THEN** the system returns an empty list without raising an error

### Requirement: Ingest DOCX documents as embedded images
The system SHALL extract all embedded inline images from a DOCX file and yield each as a separate image for processing.

#### Scenario: DOCX with embedded images
- **WHEN** a DOCX file containing one or more embedded images is ingested
- **THEN** the system yields each embedded image as a PIL Image in document order

#### Scenario: DOCX with no embedded images
- **WHEN** a DOCX file contains no embedded images
- **THEN** the system returns an empty list without raising an error

### Requirement: Ingest standalone image files
The system SHALL load PNG and JPG files directly as a single-element list containing the loaded image.

#### Scenario: Valid PNG or JPG file
- **WHEN** a PNG or JPG file path is provided
- **THEN** the system returns a list with exactly one PIL Image

### Requirement: Reject unsupported file formats
The system SHALL raise a ValueError with a descriptive message when given a file with an extension other than .pdf, .docx, .png, or .jpg/.jpeg.

#### Scenario: Unsupported extension
- **WHEN** a file with extension .xlsx or .txt is provided
- **THEN** the system raises ValueError naming the unsupported extension
