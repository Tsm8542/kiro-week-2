"""
Unit tests for utility functions.
"""

import pytest
import json
import os
import tempfile
import shutil
from pathlib import Path
from hypothesis import given, strategies as st
from src.utils import (
    load_config, is_supported_image, get_file_creation_time,
    ensure_directories
)


class TestConfigLoading:
    """Tests for configuration loading."""
    
    def test_load_default_config(self):
        """Test loading default configuration when file doesn't exist."""
        config = load_config("nonexistent.json")
        assert config["input_folder"] == "Screenshots"
        assert config["output_folder"] == "output"
        assert config["archive_folder"] == "archive"
        assert config["batch_time_window_minutes"] == 2
    
    def test_load_valid_config(self):
        """Test loading valid configuration file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            config_data = {
                "input_folder": "custom_input",
                "output_folder": "custom_output",
                "batch_time_window_minutes": 5
            }
            with open(config_path, 'w') as f:
                json.dump(config_data, f)
            
            config = load_config(config_path)
            assert config["input_folder"] == "custom_input"
            assert config["output_folder"] == "custom_output"
            assert config["batch_time_window_minutes"] == 5
    
    def test_load_invalid_json(self):
        """Test loading invalid JSON raises SystemExit."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            with open(config_path, 'w') as f:
                f.write("{ invalid json }")
            
            with pytest.raises(SystemExit):
                load_config(config_path)


class TestImageDetection:
    """Tests for image format detection."""
    
    @given(st.sampled_from(['.png', '.PNG', '.jpg', '.JPG', '.jpeg', '.JPEG']))
    def test_supported_images(self, ext):
        """Property: All supported image extensions are recognized."""
        filename = f"screenshot{ext}"
        assert is_supported_image(filename) is True
    
    @given(st.sampled_from(['.txt', '.doc', '.pdf', '.gif', '.bmp', '.exe']))
    def test_unsupported_images(self, ext):
        """Property: Unsupported extensions are rejected."""
        filename = f"file{ext}"
        assert is_supported_image(filename) is False
    
    def test_no_extension(self):
        """Test file with no extension is rejected."""
        assert is_supported_image("screenshot") is False


class TestDirectoryCreation:
    """Tests for directory creation."""
    
    def test_ensure_directories_creates_all(self):
        """Test that ensure_directories creates all required folders."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = {
                "input_folder": os.path.join(tmpdir, "input"),
                "output_folder": os.path.join(tmpdir, "output"),
                "archive_folder": os.path.join(tmpdir, "archive")
            }
            
            ensure_directories(config)
            
            assert os.path.exists(config["input_folder"])
            assert os.path.exists(config["output_folder"])
            assert os.path.exists(config["archive_folder"])
    
    def test_ensure_directories_idempotent(self):
        """Test that ensure_directories is idempotent."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = {
                "input_folder": os.path.join(tmpdir, "input"),
                "output_folder": os.path.join(tmpdir, "output"),
                "archive_folder": os.path.join(tmpdir, "archive")
            }
            
            # Call twice
            ensure_directories(config)
            ensure_directories(config)
            
            # Should still exist
            assert os.path.exists(config["input_folder"])
            assert os.path.exists(config["output_folder"])
            assert os.path.exists(config["archive_folder"])


class TestFileTimestamp:
    """Tests for file timestamp retrieval."""
    
    def test_get_file_creation_time(self):
        """Test retrieving file creation time."""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = os.path.join(tmpdir, "test.txt")
            with open(test_file, 'w') as f:
                f.write("test")
            
            timestamp = get_file_creation_time(test_file)
            assert isinstance(timestamp, (int, float))
            assert timestamp > 0
    
    def test_get_nonexistent_file_time(self):
        """Test retrieving time for nonexistent file returns 0."""
        timestamp = get_file_creation_time("/nonexistent/file.txt")
        assert timestamp == 0
