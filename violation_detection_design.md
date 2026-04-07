# Violation Detection & Evidence Capture Module Design

**Developer:** Micah Sagero (SCT212-0056/2023)
**Course:** ICS 2313 Software Testing and Quality Assurance

## 1. Introduction

This document outlines the design for the **Violation Detection & Evidence Capture** module, referred to as Developer 3. This module is responsible for identifying traffic violations, specifically vehicles crossing a defined stop line, and capturing visual evidence of these violations. It will also log these incidents for further processing by other modules.

## 2. Module Responsibilities

As per the requirements, this module will:
*   Detect if tracked vehicles commit violations (e.g., crossing a stop line).
*   Capture evidence (images/videos) when a violation occurs.
*   Log violations in a simple CSV/JSON database initially.

## 3. Integration Points

*   **Input:** Receives tracked vehicle information from Developer 2.
*   **Output:** Returns violation log and evidence path to Developer 4 (Dashboard Module).
*   **Internal:** Communicates with a database (CSV/JSON).

## 4. Module Components

This module will consist of two primary Python files: `violation.py` and `logger.py`.

### 4.1 `violation.py`

This file will contain the core logic for detecting violations and saving evidence.

#### 4.1.1 `check_violation(vehicle_info, stop_line_config)`

*   **Purpose:** Determines if a given vehicle has committed a violation.
*   **Parameters:**
    *   `vehicle_info`: A dictionary or object containing information about the tracked vehicle. This is expected to come from Developer 2. It should include at least the vehicle's current position (e.g., `{'id': 'v1', 'position': (x, y), 'bounding_box': (x1, y1, x2, y2)}`).
    *   `stop_line_config`: A dictionary or object defining the stop line. This will be configurable. For initial implementation, it could be `{'y_coordinate': 500, 'direction': 'southbound'}` or `{'region_of_interest': [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]}`.
*   **Logic:**
    1.  Extract the vehicle's relevant position data from `vehicle_info`.
    2.  Compare the vehicle's position with the `stop_line_config` to determine if a crossing has occurred.
    3.  Consider edge cases and thresholds for accurate detection.
*   **Returns:** `True` if a violation is detected, `False` otherwise.

#### 4.1.2 `save_evidence(frame, vehicle_id, output_dir)`

*   **Purpose:** Saves an image or video frame as evidence of a violation.
*   **Parameters:**
    *   `frame`: The image frame (e.g., a NumPy array representing the image) at the time of the violation.
    *   `vehicle_id`: The unique identifier of the vehicle involved in the violation.
    *   `output_dir`: The directory where evidence files should be saved.
*   **Logic:**
    1.  Generate a unique filename for the evidence (e.g., `vehicle_id_timestamp.jpg`).
    2.  Save the `frame` to the specified `output_dir`.
    3.  Handle potential file I/O errors.
*   **Returns:** The full path to the saved evidence file.

### 4.2 `logger.py`

This file will handle the logging of violation incidents.

#### 4.2.1 `log_violation(vehicle_id, image_path, timestamp, log_file_path)`

*   **Purpose:** Logs violation details to a persistent storage.
*   **Parameters:**
    *   `vehicle_id`: The unique identifier of the vehicle.
    *   `image_path`: The file path to the captured evidence image/video.
    *   `timestamp`: The time when the violation occurred.
    *   `log_file_path`: The path to the CSV or JSON log file.
*   **Logic (CSV Implementation):**
    1.  Open the `log_file_path` in append mode.
    2.  If the file is new or empty, write the CSV header (`vehicle_id,image_path,timestamp`).
    3.  Append a new row with the `vehicle_id`, `image_path`, and `timestamp`.
    4.  Ensure proper CSV formatting and handling of special characters.
*   **Returns:** `True` on successful logging, `False` otherwise.

## 5. Data Structures

*   **Vehicle Information (from Developer 2):**
    ```python
    {
        'id': 'string',          # Unique vehicle identifier
        'position': (int, int),  # Current (x, y) centroid of the vehicle
        'bounding_box': (int, int, int, int), # (x1, y1, x2, y2) bounding box coordinates
        'speed': float,          # Current speed of the vehicle
        'direction': 'string'    # e.g., 'northbound', 'southbound'
    }
    ```
*   **Stop Line Configuration:**
    ```python
    {
        'type': 'y_coordinate',  # or 'region_of_interest'
        'value': 500,            # Y-coordinate for stop line
        'direction': 'southbound' # Direction of traffic for which this stop line applies
    }
    # or for region of interest
    {
        'type': 'region_of_interest',
        'coordinates': [(x1, y1), (x2, y2), (x3, y3), (x4, y4)], # Polygon coordinates
        'direction': 'southbound' # Direction of traffic for which this stop line applies
    }
    ```
*   **Violation Log Entry:**
    ```csv
    vehicle_id,image_path,timestamp
    ```

## 6. Initial Database Choice: CSV

For the initial implementation, a CSV file will be used for logging violations due to its simplicity and ease of implementation. The `logger.py` module will manage this CSV file. Future integration with SQL/NoSQL databases will involve modifying `logger.py` to use appropriate database connectors and queries.

## 7. Configuration

Configuration parameters such as the stop line definition, evidence storage directory, and log file path will be externalized (e.g., via a `config.py` file or environment variables) to allow for easy modification without code changes.

## 8. Next Steps

1.  Implement `violation.py`.
2.  Implement `logger.py`.
3.  Create a simple `main.py` or test script to simulate vehicle input and demonstrate functionality.
4.  Refine configuration management.
