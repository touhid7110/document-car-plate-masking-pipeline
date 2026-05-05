## ADDED Requirements

### Requirement: Accept one or more input file paths
The CLI SHALL accept one or more positional arguments representing input document paths and process each in sequence.

#### Scenario: Single document provided
- **WHEN** the CLI is invoked with one input file path
- **THEN** that document is processed and an output file is written

#### Scenario: Multiple documents provided
- **WHEN** the CLI is invoked with three input file paths
- **THEN** all three documents are processed and three output files are written

### Requirement: Accept output directory argument
The CLI SHALL accept an `--output-dir` option (default: `./output`) specifying the directory where all redacted files and the audit log are written.

#### Scenario: Custom output directory
- **WHEN** `--output-dir ./redacted` is specified
- **THEN** all output files are written under `./redacted/`

### Requirement: Accept masking method option
The CLI SHALL accept a `--mask` option with choices "solid", "blur", "pixelate" (default: "solid").

#### Scenario: Blur selected via CLI
- **WHEN** `--mask blur` is passed
- **THEN** all plate regions are masked using Gaussian blur

### Requirement: Accept independent confidence threshold options
The CLI SHALL accept `--car-conf` (float, default 0.4) and `--plate-conf` (float, default 0.5) options that set the respective YOLO confidence thresholds.

#### Scenario: Custom thresholds applied
- **WHEN** `--car-conf 0.6 --plate-conf 0.7` is passed
- **THEN** the pipeline uses those values as its confidence thresholds

### Requirement: Accept plate model path option
The CLI SHALL accept a `--plate-model` option (default: `models/license_plate_detector.pt`) specifying the path to the fine-tuned plate detector weights.

#### Scenario: Custom model path
- **WHEN** `--plate-model /path/to/custom.pt` is passed
- **THEN** the plate detector loads weights from that path

### Requirement: Print per-document progress to stdout
The CLI SHALL print a line for each document as it begins and completes processing, including the document filename, page count, and total detections found.

#### Scenario: Progress output during batch run
- **WHEN** a three-document batch is processed
- **THEN** six progress lines are printed (start + complete per document)

### Requirement: Exit with non-zero code on any document failure
If processing any document raises an unhandled exception, the CLI SHALL log the error, skip that document, and exit with code 1 after completing all other documents.

#### Scenario: One document fails in a batch
- **WHEN** one of three documents raises an exception during processing
- **THEN** the other two documents are processed normally, an error is logged, and the CLI exits with code 1
