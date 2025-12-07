"""
Filesystem watcher for screenshot detection and batch processing.
"""

import os
import logging
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from src.utils import is_supported_image, move_to_archive
from src.converter import convert_to_pdf


class ScreenshotWatcher(FileSystemEventHandler):
    """
    Watches for new screenshot files and triggers batch processing.
    """
    
    def __init__(self, config):
        """
        Initialize the watcher.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.batch_files = []
        self.batch_timer = None
        self.batch_lock = threading.Lock()
        self.input_folder = config["input_folder"]
        logging.info(f"ScreenshotWatcher initialized for folder: {self.input_folder}")
    
    def on_created(self, event):
        """
        Handle file creation events.
        
        Args:
            event: FileSystemEvent object
        """
        if event.is_directory:
            return
        
        filename = os.path.basename(event.src_path)
        
        # Check if it's a supported image
        if not is_supported_image(filename):
            logging.debug(f"Ignoring unsupported file: {filename}")
            return
        
        logging.info(f"Screenshot detected: {filename}")
        
        with self.batch_lock:
            # Add to batch
            self.batch_files.append(event.src_path)
            logging.info(f"Added to batch. Batch size: {len(self.batch_files)}")
            
            # Start or restart timer
            self.start_batch_timer()
    
    def start_batch_timer(self):
        """
        Start or restart the batch processing timer.
        """
        # Cancel existing timer if any
        if self.batch_timer is not None:
            self.batch_timer.cancel()
        
        # Create new timer
        time_window = self.config["batch_time_window_minutes"] * 60
        self.batch_timer = threading.Timer(
            time_window,
            self.process_batch
        )
        self.batch_timer.daemon = True
        self.batch_timer.start()
        logging.info(f"Batch timer started: {self.config['batch_time_window_minutes']} minutes")
    
    def process_batch(self):
        """
        Process the current batch of screenshots.
        """
        with self.batch_lock:
            if not self.batch_files:
                logging.debug("No files in batch to process")
                return
            
            files_to_process = self.batch_files.copy()
            self.batch_files = []
            
            logging.info(f"Processing batch with {len(files_to_process)} files")
            
            # Convert to PDF
            pdf_path = convert_to_pdf(files_to_process, self.config)
            
            if pdf_path:
                # Archive original files
                for file_path in files_to_process:
                    move_to_archive(file_path, self.config["archive_folder"])
                logging.info(f"Batch processing complete: {pdf_path}")
            else:
                logging.error("Batch processing failed, files retained in input folder")


def start_watcher(config):
    """
    Start the filesystem watcher.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        Observer: The watchdog observer instance
    """
    event_handler = ScreenshotWatcher(config)
    observer = Observer()
    observer.schedule(event_handler, config["input_folder"], recursive=False)
    observer.start()
    logging.info("Filesystem watcher started")
    return observer
