"""
Name: Micah Sagero
Reg no: SCT212-0056/2023
Course: ICS 2313 SOFTWARE TESTING AND QUALITY ASSURANCE

Module: logger.py
Description: This module handles the logging of traffic violations to a persistent 
             storage (CSV/JSON database). It records the vehicle ID, evidence 
             image path, and the timestamp of the violation.
"""

import csv
import json
import os
from datetime import datetime

def log_violation(vehicle_id, image_path, timestamp=None, log_file='violations.csv', format='csv'):
    """
    Logs a violation incident to a persistent storage file.
    
    Args:
        vehicle_id (str/int): The unique identifier of the violating vehicle.
        image_path (str): The file path to the captured evidence image.
        timestamp (str): The time of the violation. If None, current time is used.
        log_file (str): The path to the log file (database).
        format (str): The format of the log file ('csv' or 'json').
        
    Returns:
        bool: True if logging was successful, False otherwise.
    """
    # Use current time if timestamp is not provided
    if timestamp is None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    # Data to be logged
    violation_data = {
        'vehicle_id': vehicle_id,
        'image_path': image_path,
        'timestamp': timestamp
    }
    
    try:
        if format.lower() == 'csv':
            # Check if file exists to determine if header needs to be written
            file_exists = os.path.isfile(log_file)
            
            with open(log_file, mode='a', newline='') as csv_file:
                fieldnames = ['vehicle_id', 'image_path', 'timestamp']
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
                
                # Write header only if the file is new
                if not file_exists:
                    writer.writeheader()
                
                # Append the violation record
                writer.writerow(violation_data)
                
        elif format.lower() == 'json':
            # Load existing data if file exists, otherwise start with an empty list
            if os.path.isfile(log_file):
                with open(log_file, 'r') as json_file:
                    try:
                        data = json.load(json_file)
                    except json.JSONDecodeError:
                        data = []
            else:
                data = []
                
            # Append the new violation record
            data.append(violation_data)
            
            # Write the updated list back to the JSON file
            with open(log_file, 'w') as json_file:
                json.dump(data, json_file, indent=4)
        
        else:
            print(f"Unsupported log format: {format}")
            return False
            
        return True
        
    except Exception as e:
        print(f"An error occurred while logging violation: {e}")
        return False

if __name__ == "__main__":
    # Simple test case for the module
    print("Testing logger.py...")
    
    test_id = "V101"
    test_path = "evidence/violation_V101_20260407_120000.jpg"
    
    # Test CSV logging
    success_csv = log_violation(test_id, test_path, log_file='test_violations.csv', format='csv')
    print(f"CSV Logging status: {success_csv}")
    
    # Test JSON logging
    success_json = log_violation(test_id, test_path, log_file='test_violations.json', format='json')
    print(f"JSON Logging status: {success_json}")
    
    # Verify file creation
    if os.path.exists('test_violations.csv'):
        print("CSV log file created successfully.")
    if os.path.exists('test_violations.json'):
        print("JSON log file created successfully.")
