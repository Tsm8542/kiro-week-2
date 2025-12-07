"""
Utility functions for configuration, logging, and file operations.
"""

import json
import logging
import os
from pathlib import Path
from datetime import datetime
import shutil


def load_config(config_path="src/config.json"):
    """
    Load configuration from JSON file with defaults.
    
    Args:
        config_path: Path to config.json file
        
    Returns:
        dict: Configuration dictionary
        
    Raises:
        SystemExit: If config file is invalid
    """
    defaults = {
        "input_folder": "Screenshots",
        "output_folder": "output",
        "archive_folder": "archive",
        "batch_time_window_minutes": 2,
        "pdf_filename_format": "screenshots_%Y-%m-%d_%H-%M-%S.pdf"
    }
    
    try:
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = json.load(f)
            # Merge with defaults
            config = {**defaults, **config}
            logging.info(f"Configuration loaded from {config_path}")
            return config
        else:
            logging.warning(f"Config file not found at {config_path}, using defaults")
            return defaults
    except json.JSONDecodeError as e:
        logging.error(f"Invalid JSON in config file: {e}")
        raise SystemExit(1)
    except Exception as e:
        logging.error(f"Error loading configuration: {e}")
        raise SystemExit(1)


def setup_logging(log_file="app.log"):
    """
    Configure logging for the application.
    
    Args:
        log_file: Path to log file
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )


def ensure_directories(config):
    """
    Create required directories if they don't exist.
    
    Args:
        config: Configuration dictionary
    """
    directories = [
        config["input_folder"],
        config["output_folder"],
        config["archive_folder"]
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        logging.info(f"Ensured directory exists: {directory}")


def get_file_creation_time(file_path):
    """
    Get file creation time in a cross-platform way.
    
    Args:
        file_path: Path to file
        
    Returns:
        float: Creation timestamp
    """
    try:
        # Use stat to get creation time (works on Windows, macOS, Linux)
        stat_info = os.stat(file_path)
        # Prefer ctime on Unix, birthtime on macOS
        if hasattr(stat_info, 'st_birthtime'):
            return stat_info.st_birthtime
        else:
            return stat_info.st_ctime
    except Exception as e:
        logging.error(f"Error getting creation time for {file_path}: {e}")
        return 0


def move_to_archive(file_path, archive_folder):
    """
    Move a file to the archive folder.
    
    Args:
        file_path: Path to file to archive
        archive_folder: Path to archive folder
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Create archive subdirectory with date
        today = datetime.now().strftime("%Y-%m-%d")
        archive_subdir = os.path.join(archive_folder, today)
        Path(archive_subdir).mkdir(parents=True, exist_ok=True)
        
        # Move file
        filename = os.path.basename(file_path)
        destination = os.path.join(archive_subdir, filename)
        shutil.move(file_path, destination)
        logging.info(f"Archived file: {file_path} -> {destination}")
        return True
    except Exception as e:
        logging.error(f"Error archiving file {file_path}: {e}")
        return False


def is_supported_image(filename):
    """
    Check if file is a supported image format.
    
    Args:
        filename: Name of file
        
    Returns:
        bool: True if PNG or JPG
    """
    supported_extensions = {'.png', '.jpg', '.jpeg'}
    _, ext = os.path.splitext(filename)
    return ext.lower() in supported_extensions
