"""
Image to PDF conversion module.
"""

import os
import logging
from datetime import datetime
from PIL import Image
from src.utils import get_file_creation_time


def sort_images_by_timestamp(file_paths):
    """
    Sort image files by creation timestamp.
    
    Args:
        file_paths: List of absolute file paths
        
    Returns:
        list: Sorted list of file paths (oldest first)
    """
    try:
        # Create list of (path, timestamp) tuples
        files_with_times = [
            (path, get_file_creation_time(path))
            for path in file_paths
        ]
        
        # Sort by timestamp
        sorted_files = sorted(files_with_times, key=lambda x: x[1])
        
        # Extract just the paths
        result = [path for path, _ in sorted_files]
        logging.info(f"Sorted {len(result)} images by creation time")
        return result
    except Exception as e:
        logging.error(f"Error sorting images: {e}")
        return file_paths


def create_pdf_from_images(image_paths, output_path):
    """
    Create a PDF from a list of image files.
    
    Args:
        image_paths: List of absolute paths to image files (in order)
        output_path: Path where PDF should be saved
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if not image_paths:
            logging.warning("No images provided for PDF creation")
            return False
        
        # Open all images
        images = []
        for path in image_paths:
            try:
                img = Image.open(path)
                # Convert RGBA to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    images.append(rgb_img)
                else:
                    images.append(img.convert('RGB'))
            except Exception as e:
                logging.error(f"Error opening image {path}: {e}")
                return False
        
        if not images:
            logging.warning("No valid images to convert")
            return False
        
        # Save as PDF
        images[0].save(
            output_path,
            save_all=True,
            append_images=images[1:],
            optimize=False
        )
        logging.info(f"PDF created successfully: {output_path}")
        return True
    except Exception as e:
        logging.error(f"Error creating PDF: {e}")
        return False


def generate_pdf_filename(config):
    """
    Generate PDF filename using configured format.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        str: Filename with timestamp
    """
    try:
        format_string = config.get("pdf_filename_format", "screenshots_%Y-%m-%d_%H-%M-%S.pdf")
        filename = datetime.now().strftime(format_string)
        logging.info(f"Generated PDF filename: {filename}")
        return filename
    except Exception as e:
        logging.error(f"Error generating PDF filename: {e}")
        return "screenshots_default.pdf"


def convert_to_pdf(image_paths, config):
    """
    Main conversion function: sort images and create PDF.
    
    Args:
        image_paths: List of absolute paths to image files
        config: Configuration dictionary
        
    Returns:
        str: Path to created PDF, or None if failed
    """
    try:
        if not image_paths:
            logging.warning("No images to convert")
            return None
        
        # Sort images by timestamp
        sorted_paths = sort_images_by_timestamp(image_paths)
        
        # Generate output filename
        pdf_filename = generate_pdf_filename(config)
        output_path = os.path.join(config["output_folder"], pdf_filename)
        
        # Create PDF
        success = create_pdf_from_images(sorted_paths, output_path)
        
        if success:
            logging.info(f"Conversion complete: {len(sorted_paths)} images -> {output_path}")
            return output_path
        else:
            logging.error("PDF creation failed")
            return None
    except Exception as e:
        logging.error(f"Error in convert_to_pdf: {e}")
        return None
