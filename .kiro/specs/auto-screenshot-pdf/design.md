# Design Document

## Overview

The Auto Screenshot to PDF Automation tool is a Python-based filesystem watcher that monitors a designated screenshots folder, batches images by creation time, converts them to PDF, and archives the originals. The system runs continuously, detecting new files in real-time and processing them according to configurable parameters.

## Architecture

The system follows a modular, event-driven architecture:

```
┌─────────────────────────────────────────────────────────┐
│                    Main Application                      │
│                   (main.py)                              │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
   ┌────────┐  ┌────────┐  ┌──────────┐
   │Watcher │  │Converter│  │Utils     │
   │        │  │         │  │(Config,  │
   │(watchdog)│ │(Pillow) │  │Logging)  │
   └────────┘  └────────┘  └──────────┘
        │            │            │
        └────────────┼────────────┘
                     │
        ┌────────────▼────────────┐
        │  Filesystem Operations  │
        │  (Input, Output,        │
        │   Archive folders)      │
        └─────────────────────────┘
```

## Components and Interfaces

### 1. Main Application (main.py)
- **Responsibility**: Orchestrates the entire workflow
- **Key Functions**:
  - `main()`: Entry point, initializes configuration and starts the watcher
  - Handles graceful shutdown on interrupt signals

### 2. Watcher Module (watcher.py)
- **Responsibility**: Monitors filesystem for new screenshot files
- **Key Classes**:
  - `ScreenshotWatcher`: Extends watchdog's FileSystemEventHandler
  - Detects PNG/JPG files in the input folder
  - Triggers batch processing when time window expires
- **Key Functions**:
  - `on_created()`: Handles new file detection
  - `start_batch_timer()`: Initiates the time window countdown
  - `process_batch()`: Triggers conversion when window closes

### 3. Converter Module (converter.py)
- **Responsibility**: Converts batched screenshots to PDF
- **Key Functions**:
  - `convert_to_pdf()`: Main conversion function
  - `sort_images_by_timestamp()`: Orders images chronologically
  - `create_pdf_from_images()`: Uses Pillow to generate PDF
  - `generate_pdf_filename()`: Creates timestamped filename

### 4. Utils Module (utils.py)
- **Responsibility**: Configuration, logging, and helper functions
- **Key Functions**:
  - `load_config()`: Reads and validates config.json
  - `setup_logging()`: Configures logging system
  - `ensure_directories()`: Creates required folders
  - `move_to_archive()`: Moves processed files to archive
  - `get_file_creation_time()`: Cross-platform timestamp retrieval

## Data Models

### Configuration Object
```python
{
    "input_folder": str,              # Path to screenshots folder
    "output_folder": str,             # Path to save PDFs
    "archive_folder": str,            # Path to archive processed images
    "batch_time_window_minutes": int, # Time window for batching (minutes)
    "pdf_filename_format": str        # Strftime format for PDF names
}
```

### Batch Object
```python
{
    "files": List[str],               # Absolute paths to screenshot files
    "created_times": Dict[str, float],# File path -> creation timestamp
    "batch_id": str,                  # Unique batch identifier
    "created_at": datetime            # When batch was initiated
}
```

## Correctness Properties

A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.

### Property 1: File Detection Completeness
*For any* set of valid screenshot files added to the input folder within the batch time window, all files SHALL be included in the resulting PDF.
**Validates: Requirements 1.2, 2.1**

### Property 2: Chronological Ordering
*For any* batch of screenshots with different creation timestamps, the resulting PDF SHALL contain images in ascending order by creation time.
**Validates: Requirements 2.2, 3.2**

### Property 3: Archive Consistency
*For any* successfully created PDF, all source screenshot files SHALL be moved to the archive folder and removed from the input folder.
**Validates: Requirements 4.1, 4.2**

### Property 4: PDF Filename Format
*For any* PDF created, the filename SHALL match the configured format string and contain a valid timestamp.
**Validates: Requirements 3.3, 7.4**

### Property 5: Configuration Round-Trip
*For any* valid configuration file, loading and re-saving it SHALL produce an equivalent configuration object.
**Validates: Requirements 7.1, 7.2**

### Property 6: Cross-Platform Path Handling
*For any* file operation, paths SHALL be correctly resolved on Windows, macOS, and Linux without manual path separator conversion.
**Validates: Requirements 6.1, 6.2**

## Error Handling

- **File Detection Errors**: Log and skip unsupported file types
- **PDF Creation Failures**: Log error, retain original files, alert user
- **Archive Failures**: Log error, leave files in input folder, retry on next cycle
- **Configuration Errors**: Log error and exit with clear message
- **Permission Errors**: Log and skip affected files, continue monitoring
- **Disk Space Issues**: Log warning, attempt to continue

## Testing Strategy

### Unit Testing
- Test configuration loading with valid and invalid JSON
- Test file sorting by timestamp
- Test path operations on different OS
- Test batch window logic
- Test error handling for missing files

### Property-Based Testing
- **Property 1**: Generate random sets of files with timestamps, verify all are included in PDF
- **Property 2**: Generate files with various timestamps, verify PDF order matches creation time
- **Property 3**: Generate batches, verify archive contains all processed files
- **Property 4**: Generate timestamps, verify PDF filename matches format
- **Property 5**: Generate valid configs, verify round-trip consistency
- **Property 6**: Generate paths on different OS, verify correct handling

**Testing Framework**: pytest with hypothesis for property-based testing
**Minimum Iterations**: 100 per property test
**Test Annotation Format**: `**Feature: auto-screenshot-pdf, Property {N}: {description}**`
