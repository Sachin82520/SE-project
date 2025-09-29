from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import csv
import cv2
import os
import numpy as np
from datetime import datetime
import smtplib
from email.message import EmailMessage
import winsound
import pyttsx3

class face_detector:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.marked_today = set()
        self.last_seen_time = {}
        self.unknown_start_time = None

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")

        bg_img = Image.open(r"C:\\Users\\sachin\\Downloads\\Image_fol_project\\Background.jpg")
        bg_img = bg_img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, width=screen_width, height=screen_height)

        title_lbl = Label(self.root, text="FACE RECOGNITION SYSTEM",
                          font=("Times New Roman", 36, "bold"), bg="#00353f", fg="white", padx=10, pady=10)
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

        img_1 = Image.open(r"C:\\Users\\sachin\\Downloads\\Image_fol_project\\face_recog_1.png")
        img_1 = img_1.resize((640, 640), Image.Resampling.LANCZOS)
        self.bg_photo_1 = ImageTk.PhotoImage(img_1)
        b_img_1 = Label(self.root, image=self.bg_photo_1)
        b_img_1.place(x=0, y=81, width=640, height=640)

        img_2 = Image.open(r"C:\\Users\\sachin\\Downloads\\Image_fol_project\\face_recog_bw2.png")
        img_2 = img_2.resize((640, 640), Image.Resampling.LANCZOS)
        self.bg_photo_2 = ImageTk.PhotoImage(img_2)
        b_img_2 = Label(self.root, image=self.bg_photo_2)
        b_img_2.place(x=640, y=81, width=640, height=640)

        img_2_det = Image.open(r"C:\\Users\\sachin\\Downloads\\Image_fol_project\\new_face_img.jpeg")
        img_2_det = img_2_det.resize((100, 100), Image.Resampling.LANCZOS)
        self.bg_photo_2_det = ImageTk.PhotoImage(img_2_det)

        b_img_2_det = Button(b_img_2, command=self.face_recog, image=self.bg_photo_2_det)
        b_img_2_det.place(x=0, y=410, width=100, height=100)

        train_button = Button(b_img_2, command=self.face_recog, text="Face Detector",
                              font=("Helvetica", 10, "bold"), bg="#0A0A0A", fg="white")
        train_button.place(x=0, y=510, width=100, height=30)

    def speak(self, message):
        engine = pyttsx3.init()
        engine.say(message)
        engine.runAndWait()

    def send_email_with_attachment(self, image_path):
        sender_email = "kumarsachin825220@gmail.com"
        sender_password = "hbsu jzva odpp qptj"
        receiver_email = "sachin.y@ahduni.edu.in"

        msg = EmailMessage()
        msg['Subject'] = 'Unknown Face Detected'
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg.set_content("An unknown face was detected. Screenshot attached.")

        try:
            with open(image_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(image_path)
                msg.add_attachment(file_data, maintype='image', subtype='jpeg', filename=file_name)

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(sender_email, sender_password)
                smtp.send_message(msg)
                print(f"Email sent with unknown face: {file_name}")
        except Exception as e:
            print(f"Failed to send email: {e}")

    def mark_attendence(self, i, n, d, a):
        if str(i) in self.marked_today:
            return False

        today_date = datetime.now().strftime("%d/%m/%Y")
        csv_file_path = os.path.abspath("attendance.csv")

        if os.path.exists(csv_file_path):
            with open(csv_file_path, "r", newline="", encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 6 and row[0] == str(i) and row[5] == today_date:
                        self.marked_today.add(str(i))
                        return False

        try:
            with open(csv_file_path, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                now = datetime.now()
                writer.writerow([i, n, d, a, now.strftime("%H:%M:%S"), now.strftime("%d/%m/%Y"), "Present"])
                f.flush()
                self.marked_today.add(str(i))
                return True
        except Exception as e:
            print(f"Error writing to CSV: {e}")
            return False

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []
            now = datetime.now()

            for (x, y, w, h) in features:
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                try:
                    conn = mysql.connector.connect(host="localhost", user="root", password="Sachin@1087", database="vendor")
                    my_cursor = conn.cursor()

                    my_cursor.execute("SELECT VENDOR_ID, NAME, DEPARTMENT, ADRESS FROM vendor_details WHERE VENDOR_ID = %s", (id,))
                    result = my_cursor.fetchone()
                    conn.close()

                    if result:
                        i, n, d, a = result
                        if confidence > 77:
                            last_seen = self.last_seen_time.get(str(i))
                            if last_seen is None or (now - last_seen).total_seconds() > 10:
                                marked = self.mark_attendence(i, n, d, a)
                                if marked:
                                    print(f"Successfully wrote attendance for ID {i}")
                                    self.speak(f"Mr. {n}, your attendance has been marked.")
                                self.last_seen_time[str(i)] = now
                            cv2.putText(img, f"{n} ({i})", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        else:
                            cv2.putText(img, "UNKNOWN", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            if self.unknown_start_time is None:
                                self.unknown_start_time = datetime.now()
                            duration = (now - self.unknown_start_time).total_seconds()
                            if duration >= 4:
                                face_img = img[y:y + h, x:x + w]
                                timestamp = now.strftime("%Y%m%d_%H%M%S")
                                filename = f"unknown_{timestamp}.jpg"
                                cv2.imwrite(filename, face_img)
                                self.send_email_with_attachment(filename)
                                winsound.Beep(1000, 500)
                                messagebox.showwarning("Unknown Face", "Unknown face detected! Alert has been sent.")
                                self.video_capture_flag = False
                except Exception as e:
                    print(f"Database error: {e}")

                coord = [x, y, w, h]
            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "face", clf)
            return img

        self.marked_today.clear()
        self.last_seen_time.clear()

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        self.video_capture_flag = True
        video_cp = cv2.VideoCapture(0)
        while self.video_capture_flag:
            ret, img = video_cp.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome to Face Detector", img)
            if cv2.waitKey(1) == 13:
                break

        video_cp.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = Tk()
    app = face_detector(root)
    root.mainloop()
