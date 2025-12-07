# Auto Screenshot to PDF Automation

Automatically batch and convert screenshots into a single PDF file with zero manual effort.

## Problem Statement

Manually merging screenshots into PDFs is tedious and time-consuming. Whether you're compiling assignment submissions, organizing receipts, documenting processes, or preparing materials for sharing, the repetitive task of collecting screenshots and converting them to PDF wastes valuable time.

This tool solves that problem by continuously monitoring a designated folder, automatically batching screenshots taken within a time window, converting them to a chronologically-ordered PDF, and archiving the originals—all with comprehensive logging.

## Features

- **Automatic Detection**: Continuously monitors a folder for new PNG/JPG screenshots
- **Smart Batching**: Groups screenshots by creation time within a configurable window
- **Chronological Ordering**: Arranges images in the PDF by creation timestamp
- **Auto-Archiving**: Moves processed screenshots to an archive folder to keep things organized
- **Comprehensive Logging**: Tracks all operations for troubleshooting and auditing
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Configurable**: Customize folders, time windows, and PDF naming via JSON config

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download this project:
   ```bash
   git clone <repository-url>
   cd auto-screenshot-pdf
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create the required folders (or let the app create them):
   ```bash
   mkdir Screenshots output archive
   ```

## Usage

### Basic Usage

1. Start the application:
   ```bash
   python src/main.py
   ```

2. The tool will:
   - Create necessary folders if they don't exist
   - Start monitoring the `Screenshots` folder
   - Log all activity to `app.log` and console

3. Add screenshots to the `Screenshots` folder. The tool will:
   - Detect new files within 1 second
   - Wait for the batch time window (default: 2 minutes)
   - Convert all screenshots in that window to a single PDF
   - Save the PDF to the `output` folder
   - Move original screenshots to the `archive` folder

4. Stop the application with `Ctrl+C`

### Example Workflow

```
1. Start the tool:
   $ python src/main.py
   
2. Take screenshots and save them to Screenshots/ folder
   Screenshots/
   ├── screenshot_1.png
   ├── screenshot_2.png
   └── screenshot_3.png

3. Wait 2 minutes (or configured time window)

4. Tool automatically creates:
   output/
   └── screenshots_2025-12-07_14-30-45.pdf
   
   archive/
   └── 2025-12-07/
       ├── screenshot_1.png
       ├── screenshot_2.png
       └── screenshot_3.png
```

## Customization

### Configuration File

Edit `src/config.json` to customize behavior:

```json
{
  "input_folder": "Screenshots",
  "output_folder": "output",
  "archive_folder": "archive",
  "batch_time_window_minutes": 2,
  "pdf_filename_format": "screenshots_%Y-%m-%d_%H-%M-%S.pdf"
}
```

**Configuration Options:**

- **input_folder**: Folder to monitor for new screenshots (default: `Screenshots`)
- **output_folder**: Where to save generated PDFs (default: `output`)
- **archive_folder**: Where to move processed screenshots (default: `archive`)
- **batch_time_window_minutes**: Time window in minutes to batch screenshots (default: `2`)
- **pdf_filename_format**: Strftime format for PDF filenames (default: `screenshots_%Y-%m-%d_%H-%M-%S.pdf`)

### Filename Format

The `pdf_filename_format` uses Python's strftime syntax. Common options:

- `%Y` - 4-digit year (2025)
- `%m` - 2-digit month (12)
- `%d` - 2-digit day (07)
- `%H` - 2-digit hour (14)
- `%M` - 2-digit minute (30)
- `%S` - 2-digit second (45)

Example formats:
- `screenshots_%Y-%m-%d_%H-%M-%S.pdf` → `screenshots_2025-12-07_14-30-45.pdf`
- `batch_%Y%m%d.pdf` → `batch_20251207.pdf`
- `pdf_%H%M%S.pdf` → `pdf_143045.pdf`

## Logging

All operations are logged to `app.log` and printed to the console. Log entries include:

- Application startup and configuration
- File detection events
- Batch processing details
- PDF creation status
- Archive operations
- Any errors or warnings

Example log output:
```
2025-12-07 14:28:30,123 - INFO - Configuration loaded from src/config.json
2025-12-07 14:28:30,124 - INFO - Ensured directory exists: Screenshots
2025-12-07 14:28:30,125 - INFO - Watcher is running. Press Ctrl+C to stop.
2025-12-07 14:28:45,234 - INFO - Screenshot detected: screenshot_1.png
2025-12-07 14:28:46,345 - INFO - Screenshot detected: screenshot_2.png
2025-12-07 14:30:45,456 - INFO - Processing batch with 2 files
2025-12-07 14:30:46,567 - INFO - PDF created successfully: output/screenshots_2025-12-07_14-30-45.pdf
```

## Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_converter.py

# Run property-based tests only
pytest -k "property"
```

### Test Coverage

The project includes:
- **Unit tests**: Configuration loading, file operations, PDF conversion
- **Property-based tests**: File detection, ordering, archiving, path handling

## Troubleshooting

### Screenshots not being detected

- Ensure the `input_folder` path in config.json is correct
- Check that the folder exists and is readable
- Verify file extensions are `.png` or `.jpg` (case-insensitive)
- Check `app.log` for error messages

### PDF not being created

- Verify the `output_folder` exists and is writable
- Check that images are valid PNG/JPG files
- Review `app.log` for specific error messages
- Ensure Pillow is installed: `pip install Pillow`

### Files not being archived

- Verify the `archive_folder` exists and is writable
- Check file permissions on the input folder
- Review `app.log` for permission errors

### Application crashes on startup

- Ensure Python 3.7+ is installed: `python --version`
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that `src/config.json` contains valid JSON
- Review `app.log` for detailed error messages

## Future Improvements

- **Image Compression**: Add option to compress images before PDF creation
- **Batch Size Limit**: Limit maximum images per PDF
- **Custom Naming**: Support custom PDF naming based on folder or metadata
- **Email Integration**: Automatically email generated PDFs
- **Web Dashboard**: Monitor tool status and view generated PDFs via web interface
- **Scheduled Processing**: Process batches at specific times rather than time windows
- **Image Filtering**: Filter screenshots by size, resolution, or content
- **Watermarking**: Add watermarks or metadata to generated PDFs
- **Notification System**: Send desktop notifications when PDFs are created
- **Performance Metrics**: Track processing time and file sizes

## License

This project is provided as-is for personal and commercial use.

## Support

For issues, questions, or suggestions, please check the logs and review the configuration settings. Ensure all dependencies are properly installed and that folder permissions are correct.
