"""
Main application entry point for Auto Screenshot to PDF Automation.
"""

import logging
import signal
import sys
from src.utils import load_config, setup_logging, ensure_directories
from src.watcher import start_watcher


def signal_handler(sig, frame):
    """
    Handle graceful shutdown on Ctrl+C.
    
    Args:
        sig: Signal number
        frame: Current stack frame
    """
    logging.info("Shutdown signal received, stopping watcher...")
    sys.exit(0)


def main():
    """
    Main application entry point.
    """
    # Setup logging
    setup_logging()
    logging.info("=" * 60)
    logging.info("Auto Screenshot to PDF Automation - Starting")
    logging.info("=" * 60)
    
    try:
        # Load configuration
        config = load_config()
        logging.info(f"Configuration: {config}")
        
        # Ensure directories exist
        ensure_directories(config)
        
        # Setup signal handler for graceful shutdown
        signal.signal(signal.SIGINT, signal_handler)
        
        # Start filesystem watcher
        observer = start_watcher(config)
        
        # Keep the application running
        logging.info("Watcher is running. Press Ctrl+C to stop.")
        observer.join()
        
    except SystemExit:
        raise
    except Exception as e:
        logging.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
