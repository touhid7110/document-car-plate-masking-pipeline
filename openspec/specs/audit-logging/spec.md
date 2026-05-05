## ADDED Requirements

### Requirement: Write a JSON audit log for each pipeline run
The system SHALL write a single JSON file named `audit_<ISO8601_timestamp>.json` to the output directory after processing all documents in a run. The file SHALL contain an array of document-level records.

#### Scenario: Audit log created after run
- **WHEN** the pipeline completes processing one or more documents
- **THEN** a JSON file exists in the output directory with one record per processed document

### Requirement: Record per-page detection details
Each document record in the audit log SHALL contain a `pages` array where each entry records: `page_index` (int), `detections` (array of detection objects), and `car_count` (int).

Each detection object SHALL include:
- `car_bbox`: [x1, y1, x2, y2] in page-space pixels
- `car_confidence`: float
- `plate_bbox`: [x1, y1, x2, y2] in page-space pixels
- `plate_confidence`: float
- `masking_method`: string ("solid", "blur", or "pixelate")

#### Scenario: Page with two plate detections
- **WHEN** page 2 of a document has two plate detections
- **THEN** the audit log entry for that document has a page entry with `page_index: 2` and `detections` array of length 2

#### Scenario: Page with no detections
- **WHEN** a page has no car or plate detections
- **THEN** the page entry exists in the log with `detections: []` and `car_count: 0`

### Requirement: Record run-level metadata
The audit log SHALL include a top-level `run_metadata` object with: `timestamp` (ISO8601), `masking_method`, `car_confidence_threshold`, `plate_confidence_threshold`, and `document_count`.

#### Scenario: Metadata present in log
- **WHEN** the audit log is written
- **THEN** `run_metadata` is present at the top level with all required fields populated

### Requirement: Append to existing audit log file if it exists
If an audit log file already exists at the output path, the system SHALL append the new document records to the existing array rather than overwriting the file.

#### Scenario: Second run appends to existing log
- **WHEN** an audit log already exists and a second run targets the same output directory
- **THEN** the existing log entries are preserved and new entries are appended
