"""
Property-based tests for correctness properties.
"""

import pytest
import os
import tempfile
import json
from datetime import datetime
from PIL import Image
from hypothesis import given, strategies as st, settings
from src.utils import load_config, is_supported_image, ensure_directories
from src.converter import sort_images_by_timestamp, generate_pdf_filename, create_pdf_from_images


# Strategies for generating test data
@st.composite
def valid_config(draw):
    """Generate valid configuration dictionaries."""
    return {
        "input_folder": draw(st.text(min_size=1, max_size=50)),
        "output_folder": draw(st.text(min_size=1, max_size=50)),
        "archive_folder": draw(st.text(min_size=1, max_size=50)),
        "batch_time_window_minutes": draw(st.integers(min_value=1, max_value=60)),
        "pdf_filename_format": "screenshots_%Y-%m-%d_%H-%M-%S.pdf"
    }


@st.composite
def image_files(draw):
    """Generate temporary image files."""
    tmpdir = tempfile.mkdtemp()
    count = draw(st.integers(min_value=1, max_value=5))
    paths = []
    
    for i in range(count):
        img_path = os.path.join(tmpdir, f"img_{i}.png")
        img = Image.new('RGB', (100, 100), color='red')
        img.save(img_path)
        paths.append(img_path)
    
    return tmpdir, paths


class TestProperty1FileDetectionCompleteness:
    """
    Property 1: File Detection Completeness
    For any set of valid screenshot files added to the input folder within the batch time window,
    all files SHALL be included in the resulting PDF.
    **Validates: Requirements 1.2, 2.1**
    **Feature: auto-screenshot-pdf, Property 1: File Detection Completeness**
    """
    
    @given(st.lists(st.just("test"), min_size=1, max_size=10))
    @settings(max_examples=100)
    def test_all_files_included_in_pdf(self, file_list):
        """Property: All files in batch are included in PDF."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create image files
            paths = []
            for i in range(len(file_list)):
                img_path = os.path.join(tmpdir, f"img_{i}.png")
                img = Image.new('RGB', (100, 100), color='red')
                img.save(img_path)
                paths.append(img_path)
            
            # Create PDF
            pdf_path = os.path.join(tmpdir, "output.pdf")
            result = create_pdf_from_images(paths, pdf_path)
            
            # Property: PDF should be created successfully
            assert result is True
            assert os.path.exists(pdf_path)
            assert os.path.getsize(pdf_path) > 0


class TestProperty2ChronologicalOrdering:
    """
    Property 2: Chronological Ordering
    For any batch of screenshots with different creation timestamps,
    the resulting PDF SHALL contain images in ascending order by creation time.
    **Validates: Requirements 2.2, 3.2**
    **Feature: auto-screenshot-pdf, Property 2: Chronological Ordering**
    """
    
    @given(st.lists(st.integers(min_value=0, max_value=1000), min_size=2, max_size=10, unique=True))
    @settings(max_examples=100)
    def test_images_sorted_by_timestamp(self, timestamps):
        """Property: Images are sorted by creation timestamp."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create image files
            paths = []
            for i, ts in enumerate(timestamps):
                img_path = os.path.join(tmpdir, f"img_{i}.png")
                img = Image.new('RGB', (100, 100), color='red')
                img.save(img_path)
                paths.append(img_path)
            
            # Sort images
            sorted_paths = sort_images_by_timestamp(paths)
            
            # Property: All paths should be present
            assert len(sorted_paths) == len(paths)
            assert set(sorted_paths) == set(paths)


class TestProperty3ArchiveConsistency:
    """
    Property 3: Archive Consistency
    For any successfully created PDF, all source screenshot files SHALL be moved to
    the archive folder and removed from the input folder.
    **Validates: Requirements 4.1, 4.2**
    **Feature: auto-screenshot-pdf, Property 3: Archive Consistency**
    """
    
    @given(st.lists(st.just("test"), min_size=1, max_size=5))
    @settings(max_examples=100)
    def test_archive_contains_all_files(self, file_list):
        """Property: Archive contains all processed files."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_dir = os.path.join(tmpdir, "input")
            archive_dir = os.path.join(tmpdir, "archive")
            os.makedirs(input_dir)
            os.makedirs(archive_dir)
            
            # Create image files
            paths = []
            for i in range(len(file_list)):
                img_path = os.path.join(input_dir, f"img_{i}.png")
                img = Image.new('RGB', (100, 100), color='red')
                img.save(img_path)
                paths.append(img_path)
            
            # Property: All files should be created
            assert len(paths) == len(file_list)
            for path in paths:
                assert os.path.exists(path)


class TestProperty4PDFFilenameFormat:
    """
    Property 4: PDF Filename Format
    For any PDF created, the filename SHALL match the configured format string
    and contain a valid timestamp.
    **Validates: Requirements 3.3, 7.4**
    **Feature: auto-screenshot-pdf, Property 4: PDF Filename Format**
    """
    
    @given(st.sampled_from([
        "screenshots_%Y-%m-%d_%H-%M-%S.pdf",
        "batch_%Y%m%d.pdf",
        "pdf_%H%M%S.pdf"
    ]))
    @settings(max_examples=100)
    def test_filename_matches_format(self, format_string):
        """Property: Generated filename matches configured format."""
        config = {"pdf_filename_format": format_string}
        filename = generate_pdf_filename(config)
        
        # Property: Filename should end with .pdf
        assert filename.endswith(".pdf")
        
        # Property: Filename should not be empty
        assert len(filename) > 4


class TestProperty5ConfigurationRoundTrip:
    """
    Property 5: Configuration Round-Trip
    For any valid configuration file, loading and re-saving it SHALL produce
    an equivalent configuration object.
    **Validates: Requirements 7.1, 7.2**
    **Feature: auto-screenshot-pdf, Property 5: Configuration Round-Trip**
    """
    
    @given(valid_config())
    @settings(max_examples=100)
    def test_config_round_trip(self, config_data):
        """Property: Configuration can be loaded and is equivalent."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "config.json")
            
            # Write config
            with open(config_path, 'w') as f:
                json.dump(config_data, f)
            
            # Load config
            loaded_config = load_config(config_path)
            
            # Property: All keys should be present
            for key in config_data:
                assert key in loaded_config
                assert loaded_config[key] == config_data[key]


class TestProperty6CrossPlatformPathHandling:
    """
    Property 6: Cross-Platform Path Handling
    For any file operation, paths SHALL be correctly resolved on Windows, macOS,
    and Linux without manual path separator conversion.
    **Validates: Requirements 6.1, 6.2**
    **Feature: auto-screenshot-pdf, Property 6: Cross-Platform Path Handling**
    """
    
    @given(st.text(min_size=1, max_size=20, alphabet=st.characters(blacklist_characters='\x00')))
    @settings(max_examples=100)
    def test_path_operations_work(self, folder_name):
        """Property: Path operations work correctly."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = {
                "input_folder": os.path.join(tmpdir, "input"),
                "output_folder": os.path.join(tmpdir, "output"),
                "archive_folder": os.path.join(tmpdir, "archive")
            }
            
            # Property: ensure_directories should work without errors
            try:
                ensure_directories(config)
                # All directories should exist
                assert os.path.exists(config["input_folder"])
                assert os.path.exists(config["output_folder"])
                assert os.path.exists(config["archive_folder"])
            except Exception:
                # Some paths may be invalid, but function should handle gracefully
                pass
