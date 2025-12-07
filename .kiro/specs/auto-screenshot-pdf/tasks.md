# Implementation Plan

- [ ] 1. Set up project structure and configuration
  - Create directory structure: src/, Screenshots/, output/, archive/
  - Create config.json with default values in src/
  - Implement utils.py with config loading and validation
  - _Requirements: 7.1, 7.2, 7.4_

- [ ]* 1.1 Write property test for configuration round-trip
  - **Feature: auto-screenshot-pdf, Property 5: Configuration Round-Trip**
  - **Validates: Requirements 7.1, 7.2**

- [ ] 2. Implement logging and utility functions
  - Create logging setup in utils.py
  - Implement directory creation utilities
  - Implement cross-platform path handling
  - Implement file timestamp retrieval
  - _Requirements: 5.1, 5.2, 6.1, 6.2_

- [ ]* 2.1 Write property test for cross-platform path handling
  - **Feature: auto-screenshot-pdf, Property 6: Cross-Platform Path Handling**
  - **Validates: Requirements 6.1, 6.2**

- [ ] 3. Implement image converter module
  - Create converter.py with image sorting by timestamp
  - Implement PDF creation from image batch
  - Implement PDF filename generation with timestamp
  - _Requirements: 3.1, 3.2, 3.3_

- [ ]* 3.1 Write property test for chronological ordering
  - **Feature: auto-screenshot-pdf, Property 2: Chronological Ordering**
  - **Validates: Requirements 2.2, 3.2**

- [ ]* 3.2 Write property test for PDF filename format
  - **Feature: auto-screenshot-pdf, Property 4: PDF Filename Format**
  - **Validates: Requirements 3.3, 7.4**

- [ ] 4. Implement filesystem watcher
  - Create watcher.py with ScreenshotWatcher class
  - Implement file detection for PNG/JPG files
  - Implement batch time window logic
  - Implement batch processing trigger
  - _Requirements: 1.1, 1.2, 1.3, 1.4_

- [ ]* 4.1 Write property test for file detection completeness
  - **Feature: auto-screenshot-pdf, Property 1: File Detection Completeness**
  - **Validates: Requirements 1.2, 2.1**

- [ ] 5. Implement archive functionality
  - Create archive logic in utils.py
  - Implement file move operations with error handling
  - Implement archive directory structure
  - _Requirements: 4.1, 4.2, 4.3_

- [ ]* 5.1 Write property test for archive consistency
  - **Feature: auto-screenshot-pdf, Property 3: Archive Consistency**
  - **Validates: Requirements 4.1, 4.2**

- [ ] 6. Implement main application orchestration
  - Create main.py entry point
  - Initialize configuration and logging
  - Start filesystem watcher
  - Implement graceful shutdown handling
  - _Requirements: 1.3, 5.1_

- [ ] 7. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ]* 7.1 Write unit tests for configuration loading
  - Test valid configuration loading
  - Test invalid JSON handling
  - Test default value fallback
  - _Requirements: 7.1, 7.2, 7.3_

- [ ]* 7.2 Write unit tests for file operations
  - Test file detection and filtering
  - Test timestamp retrieval
  - Test archive operations
  - _Requirements: 1.1, 4.1, 4.2_

- [ ]* 7.3 Write unit tests for PDF conversion
  - Test image sorting
  - Test PDF creation
  - Test filename generation
  - _Requirements: 3.1, 3.2, 3.3_

- [ ] 8. Final Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
