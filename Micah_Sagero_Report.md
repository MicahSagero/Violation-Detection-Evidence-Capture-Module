# ICS 2313 Software Testing and Quality Assurance
## Project Report: Violation Detection & Evidence Capture Module

**Student Name:** Micah Sagero
**Registration Number:** SCT212-0056/2023


## 1. Introduction

This report details the development of the **Violation Detection & Evidence Capture Module**, which is a key component of our traffic monitoring system project. My role, as Developer 3, was to create a system that could automatically identify traffic violations, specifically vehicles crossing a stop line, and then securely record these incidents with visual evidence. This module is designed to be robust and integrate smoothly with other parts of the overall system.

## 2. Module Responsibilities

My primary responsibilities for this module included:

*   **Violation Detection:** Implementing logic to detect when tracked vehicles commit a violation, such as crossing a designated stop line.
*   **Evidence Capture:** Developing a mechanism to capture images or video frames as evidence immediately after a violation occurs.
*   **Violation Logging:** Setting up a system to log all detected violations, including vehicle details, evidence paths, and timestamps, initially using a simple file-based database.

## 3. Implementation Details

To fulfill these responsibilities, I developed several Python files:

### 3.1 `violation.py`

This file contains the core functions for identifying violations and managing evidence:

*   `check_violation(vehicle_info, stop_line_y, direction)`: This function takes information about a tracked vehicle (its ID, position, etc.) and the stop line's configuration. It then determines if the vehicle's current position indicates it has crossed the stop line, considering the direction of traffic flow. It returns `True` for a violation and `False` otherwise.
*   `save_evidence(frame, vehicle_id, output_dir)`: When a violation is detected, this function is called to save the current video frame as an image. It generates a unique filename using the vehicle ID and timestamp, then stores the image in a specified directory. This ensures that every violation has corresponding visual proof.

### 3.2 `logger.py`

This file is dedicated to recording violation data:

*   `log_violation(vehicle_id, image_path, timestamp, log_file, format)`: This function is responsible for writing the details of a violation to a log file. It can handle both CSV and JSON formats. For CSV, it ensures that headers are written only once and new violation records are appended. For JSON, it reads existing data, appends the new record, and then writes the updated data back to the file. This provides a persistent record of all detected violations.

### 3.3 `config.py`

I created a `config.py` file to centralize all configurable parameters. This includes the `STOP_LINE_Y` coordinate, `TRAFFIC_DIRECTION` (e.g., 'down' or 'up'), and paths for `EVIDENCE_DIR` and `LOG_FILE_PATH`. This approach makes the system flexible, allowing easy adjustments without modifying the core logic files.

## 4. Integration Points

The module is designed to integrate seamlessly within the larger project:

*   **Input from Developer 2:** My module receives real-time tracked vehicle information (such as vehicle ID, current position, and bounding box) from Developer 2's module.
*   **Output to Developer 4:** After detecting and logging a violation, my module provides the violation log entry and the path to the captured evidence to Developer 4, who is responsible for the Dashboard Module. This allows for real-time display and analysis of violations.
*   **Database Communication:** The `logger.py` module directly interacts with the chosen database (CSV or JSON files) to store violation records.

## 5. Database Choice

For the initial phase of the project, I opted for a file-based database using CSV (and JSON as an alternative) due to its simplicity and ease of implementation. This allows for quick setup and testing. The design of `logger.py` is modular, making it straightforward to integrate with more advanced SQL or NoSQL databases in future iterations by simply modifying the logging functions.

## 6. Testing

I performed testing by creating a `main.py` script that simulates receiving vehicle data. This script integrates `violation.py` and `logger.py` to demonstrate the full workflow: a vehicle crosses the simulated stop line, a violation is detected, an image is saved as evidence, and the incident is logged. This testing confirmed that both detection and logging mechanisms work as intended.

## 7. Conclusion

The Violation Detection & Evidence Capture module has been successfully developed and tested. It meets all the specified requirements for detecting violations, capturing evidence, and logging incidents. The modular design and externalized configuration ensure that the module is maintainable, scalable, and ready for integration into the complete traffic monitoring system. I am confident that this module will contribute effectively to the overall project goals.
