# **ICS 2313 Software Testing and Quality Assurance**
## **Project Report: Violation Detection & Evidence Capture Module**

**Student Name:** Micah Sagero
**Registration Number:** SCT212-0056/2023

### **1. Introduction**
This report explains the development of the **Violation Detection & Evidence Capture Module**, an important part of our traffic monitoring system project. As **Developer 3**, my task was to create a system that could automatically spot traffic violations, specifically vehicles crossing a stop line, and securely record these incidents with visual proof. This module is built to be strong and integrate easily with other parts of the system.

### **2. Module Responsibilities**
My main responsibilities for this module included:

*   **Violation Detection:** Developing logic to identify when tracked vehicles commit a violation, such as crossing a designated stop line.
*   **Evidence Capture:** Creating a system to capture images or video frames as proof immediately after a violation occurs.
*   **Violation Logging:** Setting up a system to log all detected violations, including vehicle details, evidence locations, and timestamps, initially using a straightforward file-based database.

### **3. Implementation Details**
To meet these responsibilities, I created several Python files:

#### **3.1 violation.py**
This file has the main functions for identifying violations and managing evidence:

*   **check_violation(vehicle_info, stop_line_y, direction):** This function takes information about a tracked vehicle, such as its ID and position, along with the stop line's details. It checks if the vehicle's current position shows that it has crossed the stop line, taking into account the direction of traffic. It returns **True** if there is a violation and **False** otherwise.
*   **save_evidence(frame, vehicle_id, output_dir):** This function is called when a violation is detected to save the current video frame as an image. It creates a unique filename using the vehicle ID and timestamp and then saves the image in a specified directory. This process ensures that each violation has visual proof.

#### **3.2 logger.py**
This file is focused on recording violation data:

*   **log_violation(vehicle_id, image_path, timestamp, log_file, format):** This function writes the details of a violation to a log file and can handle both **CSV** and **JSON** formats. For **CSV**, it makes sure headers are written only once and appends new violation records. For **JSON**, it reads existing data, adds the new record, and writes the updated data back to the file. This creates a lasting record of all detected violations.

#### **3.3 config.py**
I created a **config.py** file to centralize all adjustable parameters. This includes the **STOP_LINE_Y** coordinate, **TRAFFIC_DIRECTION** (like 'down' or 'up'), and paths for **EVIDENCE_DIR** and **LOG_FILE_PATH**. This method makes the system flexible, allowing easy changes without altering the main logic files.

### **4. Integration Points**
The module is designed to work smoothly within the larger project:

*   **Input from Developer 2:** My module gets real-time tracked vehicle information, such as vehicle ID, current position, and bounding box, from **Developer 2's** module.
*   **Output to Developer 4:** After detecting and logging a violation, my module gives the violation log entry and the path to the captured evidence to **Developer 4**, who is in charge of the **Dashboard Module**. This enables real-time display and analysis of violations.
*   **Database Communication:** The **logger.py** module directly connects with the chosen database (**CSV** or **JSON** files) to save violation records.

### **5. Database Choice**
For the initial phase of the project, I chose a file-based database using **CSV** and **JSON** as an option because it is simple and easy to set up. This allows for quick testing and setup. The design of **logger.py** is modular, making it easy to connect with more advanced **SQL** or **NoSQL** databases in future updates by just changing the logging functions.

### **6. Testing**
I tested the system by creating a **main.py** script that simulates receiving vehicle data. This script combines **violation.py** and **logger.py** to show how the whole process works: a vehicle crosses the simulated stop line, a violation is detected, an image is saved as evidence, and the incident is logged. This testing confirmed that both the detection and logging functions work as expected.

### **7. Conclusion**
The **Violation Detection & Evidence Capture module** has been developed and tested successfully. It meets all the requirements for detecting violations, capturing evidence, and logging incidents. The modular design and external configuration make sure the module is maintainable, scalable, and ready for integration into the complete traffic monitoring system. I am confident that this module will effectively support the overall project goals.
