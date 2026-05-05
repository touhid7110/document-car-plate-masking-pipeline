## ADDED Requirements

### Requirement: Provide a file upload widget for a single document
The UI SHALL display a file uploader that accepts PDF, DOCX, PNG, and JPG files and restricts other formats.

#### Scenario: User uploads a supported file
- **WHEN** a user uploads a PDF via the file uploader
- **THEN** the file is accepted and the UI shows the filename and size

#### Scenario: User uploads an unsupported file
- **WHEN** a user attempts to upload a .xlsx file
- **THEN** the file is rejected by the uploader widget

### Requirement: Expose masking method selector
The UI SHALL display a selectbox (or radio group) allowing the user to choose the masking method: "solid", "blur", or "pixelate".

#### Scenario: User selects blur
- **WHEN** the user selects "blur" from the masking method control
- **THEN** the pipeline runs with masking_method="blur"

### Requirement: Expose confidence threshold sliders
The UI SHALL display two numeric sliders — one for car detection confidence (range 0.1–1.0, default 0.4) and one for plate detection confidence (range 0.1–1.0, default 0.5).

#### Scenario: User adjusts car confidence threshold
- **WHEN** the user moves the car confidence slider to 0.6
- **THEN** the pipeline uses car_conf_threshold=0.6 for the run

### Requirement: Run pipeline on button click
The UI SHALL have a "Process" button that, when clicked, triggers the full pipeline on the uploaded document and displays a spinner while processing.

#### Scenario: Process button clicked with a valid file
- **WHEN** a file is uploaded and the user clicks "Process"
- **THEN** a spinner appears, the pipeline runs, and results are shown upon completion

#### Scenario: Process button clicked with no file
- **WHEN** no file has been uploaded and the user clicks "Process"
- **THEN** the UI displays a warning message and does not invoke the pipeline

### Requirement: Display side-by-side original and redacted image preview
After processing, the UI SHALL show the original image (or first page image for multi-page documents) alongside the redacted version in a two-column layout.

#### Scenario: Preview after processing a PDF
- **WHEN** processing completes for a PDF
- **THEN** the UI renders the first page original on the left and the first page redacted version on the right

### Requirement: Provide a download button for the redacted document
The UI SHALL provide a "Download redacted file" button that delivers the processed output file in its original format.

#### Scenario: Download after processing
- **WHEN** processing is complete
- **THEN** a download button is visible and clicking it delivers the redacted file
