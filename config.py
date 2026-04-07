"""
Name: Micah Sagero
Reg no: SCT212-0056/2023
Course: ICS 2313 SOFTWARE TESTING AND QUALITY ASSURANCE

Module: config.py
Description: This file contains configuration parameters for the traffic violation 
             detection system, including stop line position, traffic direction, 
             and file paths for evidence and logging.
"""

# Stop line configuration
# The y-coordinate of the stop line on the video frame (e.g., 500 pixels from the top)
STOP_LINE_Y = 500

# Traffic direction: 'down' (top to bottom) or 'up' (bottom to top)
TRAFFIC_DIRECTION = 'down'

# Evidence storage configuration
# Directory where violation images will be saved
EVIDENCE_DIR = 'evidence'

# Logging configuration
# Path to the violation log file (database)
LOG_FILE_PATH = 'violations.csv'

# Log format: 'csv' or 'json'
LOG_FORMAT = 'csv'

# Integration settings
# Threshold for vehicle detection (if applicable)
DETECTION_THRESHOLD = 0.5
