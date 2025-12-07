# Requirements Document

## Introduction

The Auto Screenshot to PDF Automation tool solves the problem of manually merging screenshots into PDFs. Users frequently need to batch multiple screenshots taken within a time window and convert them into a single, chronologically-ordered PDF file. This tool continuously monitors a designated folder, detects new screenshots, batches them by time window, converts them to PDF, and archives the originals—all with comprehensive logging.

## Glossary

- **Screenshot**: A PNG or JPG image file captured by the user
- **Batch**: A collection of screenshots created within a defined time window
- **Time Window**: A configurable duration (in minutes) used to group related screenshots
- **PDF**: Portable Document Format output file containing merged screenshots
- **Archive**: A folder where original screenshot files are moved after PDF creation
- **Watcher**: A filesystem monitoring component that detects new files
- **Converter**: A component that transforms image files into a single PDF document

## Requirements

### Requirement 1

**User Story:** As a user, I want the tool to automatically detect new screenshots in a designated folder, so that I don't have to manually trigger the conversion process.

#### Acceptance Criteria

1. WHEN a new PNG or JPG file is added to the input folder THEN the system SHALL detect the file within 1 second
2. WHEN multiple files are added in rapid succession THEN the system SHALL batch them together if they fall within the configured time window
3. WHILE the system is running THEN the system SHALL continuously monitor the input folder for new files
4. IF a file with an unsupported format is added THEN the system SHALL ignore it and log the event

### Requirement 2

**User Story:** As a user, I want screenshots to be batched by creation time, so that related screenshots are grouped together in the same PDF.

#### Acceptance Criteria

1. WHEN a batch collection period ends THEN the system SHALL identify all screenshots created within the time window
2. WHEN multiple screenshots exist in a batch THEN the system SHALL sort them by creation timestamp in ascending order
3. IF only one screenshot exists in the batch window THEN the system SHALL still create a PDF with that single image
4. WHEN sorting screenshots THEN the system SHALL use file creation time as the primary sort key

### Requirement 3

**User Story:** As a user, I want screenshots converted to a single PDF in chronological order, so that the output is organized and readable.

#### Acceptance Criteria

1. WHEN a batch is ready for conversion THEN the system SHALL create a PDF containing all batched screenshots
2. WHEN creating a PDF THEN the system SHALL arrange images in chronological order from first to last
3. WHEN saving the PDF THEN the system SHALL use the configured filename format with current timestamp
4. IF PDF creation fails THEN the system SHALL log the error and retain the original screenshot files

### Requirement 4

**User Story:** As a user, I want successfully processed screenshots moved to an archive folder, so that my input folder stays clean and organized.

#### Acceptance Criteria

1. WHEN a PDF is successfully created THEN the system SHALL move all source screenshots to the archive folder
2. WHEN moving files THEN the system SHALL preserve the original filename
3. IF a file move fails THEN the system SHALL log the error and leave the original file in place
4. WHEN archiving THEN the system SHALL maintain the archive folder structure with date-based subdirectories

### Requirement 5

**User Story:** As a user, I want comprehensive logging of all operations, so that I can troubleshoot issues and track what the tool has done.

#### Acceptance Criteria

1. WHEN the system starts THEN the system SHALL log the startup event with configuration details
2. WHEN a file is detected THEN the system SHALL log the filename, size, and timestamp
3. WHEN a batch is processed THEN the system SHALL log the batch details including file count and output PDF name
4. WHEN an error occurs THEN the system SHALL log the error with full context and continue operation

### Requirement 6

**User Story:** As a user, I want the tool to work on Windows, macOS, and Linux, so that I can use it regardless of my operating system.

#### Acceptance Criteria

1. WHEN the tool runs THEN the system SHALL use cross-platform path handling
2. WHEN accessing files THEN the system SHALL use OS-agnostic path operations
3. WHEN creating directories THEN the system SHALL work correctly on all supported operating systems
4. WHEN reading configuration THEN the system SHALL handle file paths correctly on all platforms

### Requirement 7

**User Story:** As a user, I want to customize the tool's behavior through configuration, so that I can adapt it to my workflow.

#### Acceptance Criteria

1. WHEN the tool starts THEN the system SHALL load configuration from config.json
2. WHEN configuration is missing THEN the system SHALL use sensible default values
3. WHEN the configuration file is invalid THEN the system SHALL log an error and exit gracefully
4. WHEN customizing settings THEN the system SHALL support input folder, output folder, archive folder, time window, and PDF filename format
