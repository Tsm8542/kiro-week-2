# Quick Start Guide

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Run the Application

```bash
python src/main.py
```

The tool will:
- Create necessary folders (Screenshots, output, archive)
- Start monitoring the Screenshots folder
- Log all activity to app.log

## 3. Add Screenshots

Place PNG or JPG files in the `Screenshots` folder. The tool will:
- Detect them within 1 second
- Wait for the batch time window (default: 2 minutes)
- Convert all screenshots to a single PDF
- Save to `output/` folder
- Move originals to `archive/` folder

## 4. Run Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run property-based tests only
pytest -k "property"
```

## Configuration

Edit `src/config.json` to customize:
- Input/output/archive folders
- Batch time window (minutes)
- PDF filename format

## Troubleshooting

- Check `app.log` for detailed error messages
- Ensure all dependencies are installed
- Verify folder permissions
- Make sure image files are valid PNG/JPG

## Project Structure

```
auto-screenshot-pdf/
├── src/
│   ├── main.py           # Entry point
│   ├── watcher.py        # Filesystem monitoring
│   ├── converter.py      # Image to PDF conversion
│   ├── utils.py          # Configuration and utilities
│   └── config.json       # Configuration file
├── tests/
│   ├── test_utils.py     # Unit tests
│   ├── test_converter.py # Converter tests
│   └── test_properties.py # Property-based tests
├── .kiro/                # Spec documentation
├── requirements.txt      # Python dependencies
└── README.md            # Full documentation
```

## Next Steps

1. Customize `src/config.json` for your workflow
2. Run `python src/main.py` to start monitoring
3. Add screenshots to the Screenshots folder
4. Check the output folder for generated PDFs
