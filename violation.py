"""
Name: Micah Sagero
Reg no: SCT212-0056/2023
Course: ICS 2313 SOFTWARE TESTING AND QUALITY ASSURANCE

Module: violation.py
Description: This module contains the core logic for detecting traffic violations 
             (e.g., crossing a stop line) and saving visual evidence of these violations.
"""

import cv2
import os
import time
from datetime import datetime

def check_violation(vehicle, stop_line_y, direction='down'):
    """
    Detects if a tracked vehicle has committed a violation by crossing the stop line.
    
    Args:
        vehicle (dict): A dictionary containing vehicle information from Developer 2.
                        Expected keys: 'id', 'position' (tuple of x, y), 'bbox' (x, y, w, h).
        stop_line_y (int): The y-coordinate of the stop line on the frame.
        direction (str): The direction of traffic flow ('up' or 'down').
    
    Returns:
        bool: True if a violation is detected, False otherwise.
    """
    # Extract the current y-coordinate of the vehicle's centroid
    _, current_y = vehicle['position']
    
    # Logic for crossing the stop line based on traffic direction
    if direction == 'down':
        # If traffic is moving downwards, a violation occurs when the vehicle's 
        # y-coordinate exceeds the stop line's y-coordinate.
        if current_y > stop_line_y:
            return True
    elif direction == 'up':
        # If traffic is moving upwards, a violation occurs when the vehicle's 
        # y-coordinate is less than the stop line's y-coordinate.
        if current_y < stop_line_y:
            return True
            
    return False

def save_evidence(frame, vehicle_id, output_dir='evidence'):
    """
    Captures and saves an image frame as evidence of a violation.
    
    Args:
        frame (numpy.ndarray): The current video frame where the violation occurred.
        vehicle_id (str/int): The unique identifier of the violating vehicle.
        output_dir (str): The directory where evidence images will be stored.
        
    Returns:
        str: The file path of the saved evidence image, or None if saving failed.
    """
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
        except OSError as e:
            print(f"Error creating directory {output_dir}: {e}")
            return None
            
    # Generate a unique filename using vehicle ID and current timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"violation_{vehicle_id}_{timestamp}.jpg"
    file_path = os.path.join(output_dir, filename)
    
    # Save the frame as an image file using OpenCV
    try:
        success = cv2.imwrite(file_path, frame)
        if success:
            return file_path
        else:
            print(f"Failed to save evidence image to {file_path}")
            return None
    except Exception as e:
        print(f"An error occurred while saving evidence: {e}")
        return None

if __name__ == "__main__":
    # Simple test case for the module
    print("Testing violation.py...")
    
    # Mock vehicle data
    test_vehicle = {
        'id': 'V101',
        'position': (400, 550), # Centroid at (400, 550)
        'bbox': (350, 500, 100, 100)
    }
    
    stop_line = 500
    
    # Check for violation
    is_violating = check_violation(test_vehicle, stop_line, direction='down')
    print(f"Vehicle {test_vehicle['id']} violation status: {is_violating}")
    
    # Mock frame (black image)
    import numpy as np
    mock_frame = np.zeros((720, 1280, 3), dtype=np.uint8)
    cv2.putText(mock_frame, "VIOLATION TEST", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    if is_violating:
        path = save_evidence(mock_frame, test_vehicle['id'])
        if path:
            print(f"Evidence saved at: {path}")
