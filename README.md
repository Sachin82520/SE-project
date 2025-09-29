**Face Recognition & Vendor Management System**
Overview
This project is a Face Recognition System with Vendor Management built using Python (Tkinter, OpenCV, MySQL, and PIL)
It is designed to:
- Recognize faces using the webcam and mark attendance automatically.
- Detect unknown faces and send email alerts with screenshots.
- Maintain vendor details (ID, Name, Department, Address, Company, etc.) in a MySQL database.
- Capture and update photo samples for vendor records.

---

** Features**
 Face Recognition System
- Real-time face recognition using **OpenCV (LBPH Face Recognizer)*- Attendance marking in a CSV file with date and time.
- Alerts for unknown faces (beep sound + pop-up warning).
- Automatic email notifications with image attachments for unknown faces.

**Vendor Management System**
- GUI to add, update, delete, and search vendor records.
- Vendor data stored in a MySQL database.
- Fields include: Vendor ID, Name, Department, Purpose, Visit Type, Contact, Company, Address, etc.
- Option to capture and update photo samples.

---

 **Tech Stack**
- Frontend:Tkinter (Python GUI)
- Backend: MySQL (Database for vendors)
- Libraries: 
  - `opencv-python` (cv2) → Face recognition & detection
  - `PIL` (Pillow) → Image processing
  - `mysql-connector-python` → Database connectivity
  - `smtplib` → Email notifications
  - `tkinter` → GUI interface
  - `winsound` → Alert sounds
