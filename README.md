# Traffic Violation Detection & Evidence Capture Module

**Developer:** Micah Sagero (SCT212-0056/2023)
**Course:** ICS 2313 SOFTWARE TESTING AND QUALITY ASSURANCE

## 1. Introduction

This module is part of a larger traffic monitoring system. It is responsible for detecting when vehicles cross a predefined stop line, capturing image evidence of the violation, and logging the incident to a persistent database (CSV/JSON).

## 2. Module Components

*   `violation.py`: Contains the core logic for violation detection and evidence saving.
*   `logger.py`: Handles the logging of violation data to CSV or JSON files.
*   `config.py`: Centralized configuration for stop line coordinates, traffic direction, and file paths.
*   `main.py`: Integration script that demonstrates the full workflow.

## 3. Prerequisites

To run this module, you need Python 3 and the `opencv-python` library installed.

```bash
pip install opencv-python
```

## 4. How to Run

1.  Ensure all Python files (`violation.py`, `logger.py`, `config.py`, `main.py`) are in the same directory.
2.  Run the integration script:
    ```bash
    python main.py
    ```
3.  The script will simulate vehicle movements and detect violations based on the configuration in `config.py`.
4.  Detected violations will be saved as images in the `evidence/` directory and logged in `violations.csv`.

## 5. Configuration

You can modify the following parameters in `config.py`:
*   `STOP_LINE_Y`: The vertical coordinate of the stop line.
*   `TRAFFIC_DIRECTION`: Set to `'down'` or `'up'` depending on the traffic flow.
*   `LOG_FORMAT`: Set to `'csv'` or `'json'` for the desired log format.

## 6. Deliverables

*   `violation.py`
*   `logger.py`
*   `config.py`
*   `main.py`
*   `README.md`
*   `violation_detection_design.md`
*   `violations.csv` (Example log)
*   `evidence/` (Directory containing captured evidence)
