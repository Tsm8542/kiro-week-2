"""
Tests for image to PDF conversion.
"""

import pytest
import os
import tempfile
from PIL import Image
from hypothesis import given, strategies as st
from src.converter import (
    sort_images_by_timestamp, create_pdf_from_images,
    generate_pdf_filename, convert_to_pdf
)


class TestImageSorting:
    """Tests for image sorting by timestamp."""
    
    def test_sort_single_image(self):
        """Test sorting with single image."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create a test image
            img_path = os.path.join(tmpdir, "test.png")
            img = Image.new('RGB', (100, 100), color='red')
            img.save(img_path)
            
            result = sort_images_by_timestamp([img_path])
            assert len(result) == 1
            assert result[0] == img_path
    
    def test_sort_multiple_images(self):
        """Test sorting multiple images by creation time."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create multiple test images
            paths = []
            for i in range(3):
                img_path = os.path.join(tmpdir, f"test_{i}.png")
                img = Image.new('RGB', (100, 100), color='red')
                img.save(img_path)
                paths.append(img_path)
            
            # Sort should return all paths
            result = sort_images_by_timestamp(paths)
            assert len(result) == 3
            # All paths should be present
            assert set(result) == set(paths)
    
    def test_sort_empty_list(self):
        """Test sorting empty list."""
        result = sort_images_by_timestamp([])
        assert result == []


class TestPDFCreation:
    """Tests for PDF creation from images."""
    
    def test_create_pdf_single_image(self):
        """Test creating PDF from single image."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test image
            img_path = os.path.join(tmpdir, "test.png")
            img = Image.new('RGB', (100, 100), color='red')
            img.save(img_path)
            
            # Create PDF
            pdf_path = os.path.join(tmpdir, "output.pdf")
            result = create_pdf_from_images([img_path], pdf_path)
            
            assert result is True
            assert os.path.exists(pdf_path)
    
    def test_create_pdf_multiple_images(self):
        """Test creating PDF from multiple images."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test images
            paths = []
            for i in range(3):
                img_path = os.path.join(tmpdir, f"test_{i}.png")
                img = Image.new('RGB', (100, 100), color='red')
                img.save(img_path)
                paths.append(img_path)
            
            # Create PDF
            pdf_path = os.path.join(tmpdir, "output.pdf")
            result = create_pdf_from_images(paths, pdf_path)
            
            assert result is True
            assert os.path.exists(pdf_path)
    
    def test_create_pdf_empty_list(self):
        """Test creating PDF with empty image list."""
        with tempfile.TemporaryDirectory() as tmpdir:
            pdf_path = os.path.join(tmpdir, "output.pdf")
            result = create_pdf_from_images([], pdf_path)
            
            assert result is False
            assert not os.path.exists(pdf_path)
    
    def test_create_pdf_rgba_image(self):
        """Test creating PDF with RGBA image."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create RGBA image
            img_path = os.path.join(tmpdir, "test.png")
            img = Image.new('RGBA', (100, 100), color=(255, 0, 0, 128))
            img.save(img_path)
            
            # Create PDF
            pdf_path = os.path.join(tmpdir, "output.pdf")
            result = create_pdf_from_images([img_path], pdf_path)
            
            assert result is True
            assert os.path.exists(pdf_path)


class TestFilenameGeneration:
    """Tests for PDF filename generation."""
    
    def test_generate_filename_default_format(self):
        """Test generating filename with default format."""
        config = {
            "pdf_filename_format": "screenshots_%Y-%m-%d_%H-%M-%S.pdf"
        }
        filename = generate_pdf_filename(config)
        
        # Should contain 'screenshots_' and '.pdf'
        assert filename.startswith("screenshots_")
        assert filename.endswith(".pdf")
    
    def test_generate_filename_custom_format(self):
        """Test generating filename with custom format."""
        config = {
            "pdf_filename_format": "batch_%Y%m%d.pdf"
        }
        filename = generate_pdf_filename(config)
        
        assert filename.startswith("batch_")
        assert filename.endswith(".pdf")
    
    def test_generate_filename_contains_timestamp(self):
        """Test that generated filename contains valid timestamp."""
        config = {
            "pdf_filename_format": "screenshots_%Y-%m-%d_%H-%M-%S.pdf"
        }
        filename = generate_pdf_filename(config)
        
        # Extract timestamp part
        parts = filename.replace("screenshots_", "").replace(".pdf", "").split("_")
        assert len(parts) == 2  # date and time
        
        # Validate date format YYYY-MM-DD
        date_parts = parts[0].split("-")
        assert len(date_parts) == 3
        assert len(date_parts[0]) == 4  # year
        assert len(date_parts[1]) == 2  # month
        assert len(date_parts[2]) == 2  # day


class TestConvertToPDF:
    """Tests for main conversion function."""
    
    def test_convert_to_pdf_success(self):
        """Test successful conversion."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test images
            img_path = os.path.join(tmpdir, "test.png")
            img = Image.new('RGB', (100, 100), color='red')
            img.save(img_path)
            
            # Setup config
            config = {
                "output_folder": tmpdir,
                "pdf_filename_format": "test_%Y-%m-%d_%H-%M-%S.pdf"
            }
            
            # Convert
            result = convert_to_pdf([img_path], config)
            
            assert result is not None
            assert os.path.exists(result)
            assert result.endswith(".pdf")
    
    def test_convert_to_pdf_empty_list(self):
        """Test conversion with empty image list."""
        config = {
            "output_folder": "/tmp",
            "pdf_filename_format": "test.pdf"
        }
        
        result = convert_to_pdf([], config)
        assert result is None
