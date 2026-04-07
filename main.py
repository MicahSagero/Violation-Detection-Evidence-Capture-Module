"""
Name: Micah Sagero
Reg no: SCT212-0056/2023
Course: ICS 2313 SOFTWARE TESTING AND QUALITY ASSURANCE

Module: main.py
Description: This script integrates the violation detection and logging modules. 
             It simulates receiving tracked vehicle data from Developer 2 and 
             demonstrates the full workflow of detecting a violation, saving 
             evidence, and logging the incident.
"""

import cv2
import numpy as np
from datetime import datetime
import config
import violation
import logger

def simulate_traffic_monitoring():
    """
    Simulates the traffic monitoring process, receiving vehicle data and 
    processing potential violations.
    """
    print("Starting Traffic Violation Detection System...")
    print(f"Stop Line Y-Coordinate: {config.STOP_LINE_Y}")
    print(f"Traffic Direction: {config.TRAFFIC_DIRECTION}")
    print("-" * 40)

    # Mock frame (representing a video frame from a traffic camera)
    # A 720p black image with a red stop line
    frame = np.zeros((720, 1280, 3), dtype=np.uint8)
    cv2.line(frame, (0, config.STOP_LINE_Y), (1280, config.STOP_LINE_Y), (0, 0, 255), 2)
    cv2.putText(frame, "STOP LINE", (50, config.STOP_LINE_Y - 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    # Mock tracked vehicle data (simulated input from Developer 2)
    tracked_vehicles = [
        {'id': 'V101', 'position': (400, 450), 'bbox': (350, 400, 100, 100)}, # Before stop line
        {'id': 'V102', 'position': (800, 550), 'bbox': (750, 500, 100, 100)}, # After stop line (Violation)
        {'id': 'V103', 'position': (200, 480), 'bbox': (150, 430, 100, 100)}, # Before stop line
    ]

    for vehicle in tracked_vehicles:
        vehicle_id = vehicle['id']
        print(f"Processing Vehicle: {vehicle_id} at position {vehicle['position']}")

        # 1. Check for violation (Developer 3: check_violation)
        is_violating = violation.check_violation(
            vehicle, 
            config.STOP_LINE_Y, 
            config.TRAFFIC_DIRECTION
        )

        if is_violating:
            print(f"  [!] VIOLATION DETECTED for Vehicle {vehicle_id}")

            # 2. Save evidence (Developer 3: save_evidence)
            # In a real scenario, we would draw the vehicle's bbox on the frame
            x, y, w, h = vehicle['bbox']
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"VIOLATION: {vehicle_id}", (x, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            evidence_path = violation.save_evidence(
                frame, 
                vehicle_id, 
                config.EVIDENCE_DIR
            )

            if evidence_path:
                print(f"  [+] Evidence saved at: {evidence_path}")

                # 3. Log violation (Developer 3: log_violation)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                logged = logger.log_violation(
                    vehicle_id, 
                    evidence_path, 
                    timestamp, 
                    config.LOG_FILE_PATH, 
                    config.LOG_FORMAT
                )

                if logged:
                    print(f"  [+] Violation logged successfully in {config.LOG_FILE_PATH}")
                else:
                    print(f"  [-] Failed to log violation for {vehicle_id}")
            else:
                print(f"  [-] Failed to save evidence for {vehicle_id}")
        else:
            print(f"  [.] No violation for Vehicle {vehicle_id}")
        
        print("-" * 40)

if __name__ == "__main__":
    simulate_traffic_monitoring()
