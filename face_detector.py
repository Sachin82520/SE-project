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

class face_detector:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.marked_today = set()
        self.unknown_start_time = None

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")

        bg_img = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\Background.jpg")
        bg_img = bg_img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, width=screen_width, height=screen_height)

        title_lbl = Label(self.root, text="FACE RECOGNITION SYSTEM",
                          font=("Times New Roman", 36, "bold"), bg="#00353f", fg="white", padx=10, pady=10)
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

        img_1 = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\face_recog_1.png")
        img_1 = img_1.resize((640, 640), Image.Resampling.LANCZOS)
        self.bg_photo_1 = ImageTk.PhotoImage(img_1)
        b_img_1 = Label(self.root, image=self.bg_photo_1)
        b_img_1.place(x=0, y=81, width=640, height=640)

        img_2 = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\face_recog_bw2.png")
        img_2 = img_2.resize((640, 640), Image.Resampling.LANCZOS)
        self.bg_photo_2 = ImageTk.PhotoImage(img_2)
        b_img_2 = Label(self.root, image=self.bg_photo_2)
        b_img_2.place(x=640, y=81, width=640, height=640)

        img_2_det = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\new_face_img.jpeg")
        img_2_det = img_2_det.resize((100, 100), Image.Resampling.LANCZOS)
        self.bg_photo_2_det = ImageTk.PhotoImage(img_2_det)

        b_img_2_det = Button(b_img_2, command=self.face_recog, image=self.bg_photo_2_det)
        b_img_2_det.place(x=0, y=410, width=100, height=100)

        train_button = Button(b_img_2, command=self.face_recog, text="Face Detector",
                              font=("Helvetica", 10, "bold"), bg="#0A0A0A", fg="white")
        train_button.place(x=0, y=510, width=100, height=30)

    def send_email_with_attachment(self, image_path):
        sender_email = "your_email@gmail.com"
        sender_password = "your_app_password"
        receiver_email = "receiver_email@example.com"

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
            return

        print(f"Attempting to mark attendance for: ID={i}, Name={n}, Dept={d}, Address={a}")

        today_date = datetime.now().strftime("%d/%m/%Y")
        csv_file_path = os.path.abspath("attendance.csv")
        print(f"CSV file path: {csv_file_path}")

        if not os.path.exists(csv_file_path):
            print("Creating new CSV file with headers")
            try:
                with open(csv_file_path, "w", newline="", encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Name", "Department", "Address", "Time", "Date", "Status"])
                    print("Headers written successfully")
            except Exception as e:
                print(f"Error creating CSV file: {e}")
                return

        try:
            with open(csv_file_path, "r", newline="", encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 6 and row[0] == str(i) and row[5] == today_date:
                        print(f"Attendance already marked for ID {i} today in CSV file")
                        self.marked_today.add(str(i))
                        return
        except Exception as e:
            print(f"Error reading CSV file: {e}")

        try:
            with open(csv_file_path, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                now = datetime.now()
                writer.writerow([i, n, d, a, now.strftime("%H:%M:%S"), now.strftime("%d/%m/%Y"), "Present"])
                f.flush()
                print(f"Successfully wrote attendance for ID {i} to {csv_file_path}")
                self.marked_today.add(str(i))
        except Exception as e:
            print(f"Error writing to CSV: {e}")

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            if len(features) == 0:
                self.unknown_start_time = None

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                try:
                    conn = mysql.connector.connect(host="localhost", user="root", password="Sachin@1087", database="vendor")
                    my_cursor = conn.cursor()

                    my_cursor.execute("SELECT VENDOR_ID FROM vendor_details WHERE VENDOR_ID = %s", (id,))
                    i_result = my_cursor.fetchone()
                    i = str(i_result[0]) if i_result else "Unknown"

                    my_cursor.execute("SELECT NAME FROM vendor_details WHERE VENDOR_ID = %s", (id,))
                    n_result = my_cursor.fetchone()
                    n = n_result[0] if n_result else "Unknown"

                    my_cursor.execute("SELECT DEPARTMENT FROM vendor_details WHERE VENDOR_ID = %s", (id,))
                    d_result = my_cursor.fetchone()
                    d = d_result[0] if d_result else "Unknown"

                    my_cursor.execute("SELECT ADRESS FROM vendor_details WHERE VENDOR_ID = %s", (id,))
                    a_result = my_cursor.fetchone()
                    a = a_result[0] if a_result else "Unknown"

                    conn.close()

                    if confidence > 77:
                        cv2.putText(img, f"VENDOR_ID: {i}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Name: {n}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Department: {d}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        cv2.putText(img, f"Address: {a}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        self.mark_attendence(i, n, d, a)
                        self.unknown_start_time = None
                    else:
                        cv2.putText(img, "UNKNOWN FACE", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                        if self.unknown_start_time is None:
                            self.unknown_start_time = datetime.now()
                        duration = (datetime.now() - self.unknown_start_time).total_seconds()

                        if duration >= 6:
                            face_img = img[y:y + h, x:x + w]
                            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                            filename = f"unknown_{timestamp}.jpg"
                            cv2.imwrite(filename, face_img)
                            print(f"Unknown face saved: {filename}")
                            self.send_email_with_attachment(filename)
                            winsound.Beep(1000, 500)
                            messagebox.showwarning("Unknown Face", "Unknown face detected! Alert has been sent.")
                            print("Unknown face detected. Closing video stream.")
                            self.video_capture_flag = False

                except mysql.connector.Error as err:
                    print(f"Database error: {err}")
                    cv2.putText(img, "DB ERROR", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                coord = [x, y, w, h]
            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "face", clf)
            return img

        self.marked_today.clear()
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


#===================attendance ...........
    def mark_attendence(self, i, n, d, a):
        if str(i) in self.marked_today:
            return

        print(f"Attempting to mark attendance for: ID={i}, Name={n}, Dept={d}, Address={a}")

        today_date = datetime.now().strftime("%d/%m/%Y")
        csv_file_path = os.path.abspath("attendance.csv")
        print(f"CSV file path: {csv_file_path}")

        if not os.path.exists(csv_file_path):
            print("Creating new CSV file with headers")
            try:
                with open(csv_file_path, "w", newline="", encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Name", "Department", "Address", "Time", "Date", "Status"])
                    print("Headers written successfully")
            except Exception as e:
                print(f"Error creating CSV file: {e}")
                return

        try:
            with open(csv_file_path, "r", newline="", encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 6 and row[0] == str(i) and row[5] == today_date:
                        print(f"Attendance already marked for ID {i} today in CSV file")
                        self.marked_today.add(str(i))
                        return
        except Exception as e:
            print(f"Error reading CSV file: {e}")

        try:
            with open(csv_file_path, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                now = datetime.now()
                writer.writerow([i, n, d, a, now.strftime("%H:%M:%S"), now.strftime("%d/%m/%Y"), "Present"])
                f.flush()
                print(f"Successfully wrote attendance for ID {i} to {csv_file_path}")
                self.marked_today.add(str(i))
        except Exception as e:
            print(f"Error writing to CSV: {e}")






#=====================================================vendor file
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

# from vendor import v
#from tkcalendar import DateEntry


class Vendor_details:
    def __init__(self, root):
        self.root = root



        # Set full-screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        self.root.title("Vendor details system")

            # ===================== Variables for Vendor Info =====================
        self.var_VENDOR_ID = StringVar()
        self.var_NAME = StringVar()
        self.var_DOB = StringVar()
        self.var_GENDER = StringVar()
        self.var_NUMBER = StringVar()
        self.var_VENDOR_COMPANY = StringVar()
        self.var_ADRESS = StringVar()
        self.var_PHOTO = StringVar()
        self.var_DEPARTMENT = StringVar()     # Even though not in Treeview, still used in form
        self.var_VISIT_TYPE = StringVar()     # If using visit type
        self.var_PURPOSE = StringVar()        # If using purpose of visit
        self.var_VISITED_BY = StringVar()     # If tracking internal staff






        # Load and resize image to fit full screen
        img = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\Background.jpg")
        img = img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        # Place the image as a background
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=screen_width, height=screen_height)

        title_lbl = Label(
            self.root,
            text="VENDOR DETAIL SYSTEM",
            font=("Times New Roman", 36, "bold"),
            bg="#00353f",     # Deep teal (slightly richer than the background)
            fg="white",       # White text for contrast
            padx=10, pady=10
        )

        # Position it at the top, centered horizontally
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

        
        main_frame = Frame(self.root,bg='white', bd=0,relief="flat")
        main_frame.place(x=0, y=80, relwidth=1.0, height=7)

        # left label
        left_frame = LabelFrame(self.root,bd=2,relief=RIDGE)
        left_frame.place(x=5,y=90,width=650,height=540)
        
        # Current info
        Current_info = LabelFrame(left_frame,bd=2,relief=RIDGE,text="Current info",font=("time new roman",12,'bold'))
        Current_info.place(x=0,y=0,width=650,height=100)
        #Department
        dep_label=Label(Current_info,text="Department:",font=("Times New Roman",12, "bold")) 
        dep_label.grid(row=0,column=0)

        dep_combo = ttk.Combobox(Current_info,textvariable=self.var_DEPARTMENT, font=("Times New Roman", 12, "bold"), state="readonly")
        dep_combo["values"] = ("Select Department", "HR", "OT", "IT", "CSR")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1,padx=2,pady=2)

        # Purpose of Visit
        purpose_label = Label(Current_info, text="Purpose of Visit:", font=("Times New Roman", 12, "bold"))
        purpose_label.grid(row=0, column=2, padx=10,sticky=W)
        purpose_entry = Entry(Current_info,textvariable=self.var_PURPOSE, font=("Times New Roman", 12))
        purpose_entry.grid(row=0, column=3, padx=10, sticky=W)

        # Visit Type
        visit_type_label = Label(Current_info, text="Visit Type:", font=("Times New Roman", 12, "bold"))
        visit_type_label.grid(row=4, column=0, padx=10,sticky=W)
        visit_type_combo = ttk.Combobox(Current_info,textvariable=self.var_VISIT_TYPE, font=("Times New Roman", 12,"bold"), state="readonly")
        visit_type_combo["values"] = ("Select Type", "One-time", "Recurring", "Emergency")
        visit_type_combo.current(0)
        visit_type_combo.grid(row=4, column=1, padx=10, sticky=W)

        # Visited By (Staff Name)
        visited_by_label = Label(Current_info, text="Visited By (Staff):", font=("Times New Roman", 12, "bold"))
        visited_by_label.grid(row=4, column=2,padx=10, sticky=W)
        visited_by_entry = Entry(Current_info,textvariable=self.var_VISITED_BY, font=("Times New Roman", 12))
        visited_by_entry.grid(row=4, column=3, padx=10, sticky=W)

        #Vendor data
        vendor_data= LabelFrame(left_frame,bd=2,relief=RIDGE,text="Vendor data",font=("time new roman",12,'bold'))
        vendor_data.place(x=0,y=103,width=650,height=screen_height)

        # Vendor ID
        Label(vendor_data, text="Vendor ID:", font=("Times New Roman", 12, "bold")).grid(row=0, column=0, sticky=W, pady=10)
        entry_vendor_id = Entry(vendor_data,textvariable=self.var_VENDOR_ID,font=("Times New Roman", 12))
        entry_vendor_id.grid(row=0, column=1, pady=10)


        #1.Vendor Name
        Label(vendor_data, text="Vendor Name:", font=("Times New Roman", 12, "bold")).grid(row=1, column=0, sticky=W, pady=10)
        entry_name = Entry(vendor_data,textvariable=self.var_NAME, font=("Times New Roman", 12))
        entry_name.grid(row=1, column=1, pady=10)

        #2.Date of Birth
        Label(vendor_data, text="Date of Birth (DD-MM-YYYY):", font=("Times New Roman", 12, "bold")).grid(row=2, column=0, sticky=W, pady=10)
        entry_dob = Entry(vendor_data,textvariable=self.var_DOB, font=("Times New Roman", 12))
        entry_dob.grid(row=2, column=1, pady=10)

        #3.Gender
        Label(vendor_data, text="Gender:", font=("Times New Roman", 12, "bold")).grid(row=3, column=0, sticky=W, pady=10)
        gender_combo = ttk.Combobox(vendor_data,textvariable=self.var_GENDER, font=("Times New Roman", 12), state="readonly")
        gender_combo["values"] = ("Select", "Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=3, column=1, pady=10)

        #4.contact Number
        Label(vendor_data, text="Contact Number:", font=("Times New Roman", 12, "bold")).grid(row=4, column=0, sticky=W, pady=10)
        entry_contact = Entry(vendor_data,textvariable=self.var_NUMBER, font=("Times New Roman", 12))
        entry_contact.grid(row=4, column=1, pady=10)


        #vendor company
        Label(vendor_data, text="Vendor Company:", font=("Times New Roman", 12, "bold")).grid(row=5, column=0, sticky=W, pady=10)
        entry_company = Entry(vendor_data,textvariable=self.var_VENDOR_COMPANY, font=("Times New Roman", 12))
        entry_company.grid(row=5, column=1, pady=10)

        # Address 
        Label(vendor_data, text="Address:", font=("Times New Roman", 12, "bold")).grid(row=6, column=0, sticky=W, pady=10)
        entry_email = Entry(vendor_data,textvariable=self.var_ADRESS ,font=("Times New Roman", 12))
        entry_email.grid(row=6, column=1, pady=10)
        
       # Create a variable to store selected radio option
        
        self.photo_sample_var = StringVar(value="NO")
        # Radio button: Take photo sample
        Radio_n1 = ttk.Radiobutton(vendor_data,variable=self.var_PHOTO,text="Take photo sample",
        value="YES")
        Radio_n1.grid(row=7, column=0, pady=10)

        # Radio button: No photo sample
        Radio_n2 = ttk.Radiobutton(vendor_data,variable=self.var_PHOTO,text="NO photo sample",
        value="NO")
        Radio_n2.grid(row=7, column=1, pady=10)

        #button fram
        action_fram= LabelFrame(vendor_data,bd=2,relief=RIDGE)
        action_fram.place(x=0,y=350,width=650,height=35 )

        save_btn = Button(action_fram,text="SAVE",command=self.add_data,width=17, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn = Button(action_fram,text="UPDATE",command=self.update_vendor_data,width=17, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn = Button(action_fram,text="DELETE",command=self.delete_detail,width=17, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn = Button(action_fram,text="RESET",command=self.clear_fields,width=17, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        action_fram1= LabelFrame(vendor_data,bd=2,relief=RIDGE)
        action_fram1.place(x=0,y=382,width=650,height=30 )

        take_photp_sample = Button(action_fram1,command=self.generate_dataset,text="TAKE PHOTO SAMPLE",width=35, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        take_photp_sample.grid(row=0,column=0)

        update_photo_sample = Button(action_fram1,text="UPDATE PHOTO SAMPLE",width=35, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        update_photo_sample.grid(row=0,column=1)



        # right label frame
        right_frame = LabelFrame(self.root,bd=2,relief=RIDGE)
        right_frame.place(x=660,y=90,width=650,height=540)

        #Search System
        search_frame = LabelFrame(right_frame,bd=2,relief=RIDGE,text="Search System",font=("time new roman",12,'bold'))
        search_frame.place(x=0,y=0,width=583,height=80)
        
        search_label = Label(search_frame, text="Search by:", font=("Times New Roman", 12, "bold"))
        search_label.grid(row=0, column=0, padx=10,sticky=W)
        search_label_combo = ttk.Combobox(search_frame, font=("Times New Roman", 12,"bold"), state="readonly")
        search_label_combo["values"] = ("Select Type", "Vendor_ID", "contact number")
        search_label_combo.current(0)
        search_label_combo.grid(row=0, column=1, padx=10, sticky=W)

        entry_search = Entry(search_frame, font=("Times New Roman", 12))
        entry_search.grid(row=0, column=2, pady=5)

        search_btn = Button(search_frame,text="Search",width=5, font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=1)

        show_all_btn = Button(search_frame,text="Show",width=5,font=("Times New Roman", 12, "bold"),bg="blue",fg="white")
        show_all_btn.grid(row=0,column=4,padx=2)

        ########TABLE FRAME #######################
        table_frame = LabelFrame(right_frame, bd=2, relief=RIDGE)
        table_frame.place(x=0, y=81, width=583, height=400)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.vendor_table = ttk.Treeview(
            table_frame,
            columns=("VENDOR_ID", "NAME","DEPARTMENT","PURPOSE","VISITED BY","VISIT TYPE", "DOB", "GENDER", "NUMBER", "VENDOR COMPANY", "ADRESS", "PHOTO"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        #  Link scrollbars to treeview
        scroll_x.config(command=self.vendor_table.xview)
        scroll_y.config(command=self.vendor_table.yview)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        #  Define column widths
        self.vendor_table.column("VENDOR_ID", width=80)
        self.vendor_table.column("NAME", width=100)
        self.vendor_table.column("DEPARTMENT", width=100)
        self.vendor_table.column("PURPOSE", width=80)
        self.vendor_table.column("VISITED BY", width=100)
        self.vendor_table.column("VISIT TYPE", width=100)
        self.vendor_table.column("DOB", width=80)
        self.vendor_table.column("GENDER", width=70)
        self.vendor_table.column("NUMBER", width=100)
        self.vendor_table.column("VENDOR COMPANY", width=120)
        self.vendor_table.column("ADRESS", width=150)
        self.vendor_table.column("PHOTO", width=100)

        #  Define headings
        self.vendor_table.heading("VENDOR_ID", text="VENDOR ID")
        self.vendor_table.heading("NAME", text="NAME")
        self.vendor_table.heading("DEPARTMENT", text="DEPARTMENT")
        self.vendor_table.heading("PURPOSE", text="PURPOSE")
        self.vendor_table.heading("VISITED BY", text="VISITED BY")
        self.vendor_table.heading("VISIT TYPE", text="VISIT TYPEP")
        self.vendor_table.heading("DOB", text="DOB")
        self.vendor_table.heading("GENDER", text="GENDER")
        self.vendor_table.heading("NUMBER", text="NUMBER")
        self.vendor_table.heading("VENDOR COMPANY", text="VENDOR COMPANY")
        self.vendor_table.heading("ADRESS", text="ADDRESS")
        self.vendor_table.heading("PHOTO", text="PHOTO")

        self.vendor_table["show"] = "headings"
        self.vendor_table.pack(fill=BOTH, expand=1)
        self.vendor_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

    
    #######FUNCTION DECLARATION#####

    def add_data(self):
        if self.var_DEPARTMENT.get()=="Select Department" or self.var_NAME.get()=="" or self.var_VENDOR_ID =="":
            messagebox.showerror("Error","ALL field are Required!!",parent = self.root)

        else:
            try:
                conn = mysql.connector.connect(
                        host="localhost",
                        user="root",  
                        password="Sachin@1087",
                        database="vendor"
                    )

                my_cursor = conn.cursor()

                sql = """
                INSERT INTO vendor_details (
                    VENDOR_ID,
                    NAME,
                    DEPARTMENT,
                    PURPOSE,
                    `VISITED BY`,
                    `VISIT TYPE`,
                    DOB,
                    GENDER,
                    NUMBER,
                    `VENDOR COMPANY`,
                    ADRESS,
                    PHOTO
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """

                values = (
                    self.var_VENDOR_ID.get(),
                    self.var_NAME.get(),
                    self.var_DEPARTMENT.get(),
                    self.var_PURPOSE.get(),
                    self.var_VISITED_BY.get(),
                    self.var_VISIT_TYPE.get(),
                    self.var_DOB.get(),
                    self.var_GENDER.get(),
                    self.var_NUMBER.get(),
                    self.var_VENDOR_COMPANY.get(),
                    self.var_ADRESS.get(),
                    self.var_PHOTO.get()
                )

                my_cursor.execute(sql, values)

                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Vendor details has been stored successfully!!",parent= self.root)
            except Exception as es:
                messagebox.showerror("ERROR",f"Due To:{str(es)}",parent=self.root)
            
##########DATA FECHING########

    def fetch_data(self):
        conn = mysql.connector.connect(
            host="localhost",user="root",password="Sachin@1087",database="vendor")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from vendor_details")
        data=my_cursor.fetchall()

        if len(data):
            self.vendor_table.delete(*self.vendor_table.get_children())
            for i in data:
                self.vendor_table.insert("",END,values=i)
            conn.commit()
        conn.close()



    #####Get Cursor######
    def get_cursor(self,event=""):
        cursor_focus = self.vendor_table.focus()
        content = self.vendor_table.item(cursor_focus)
        data=content["values"]

        self.var_VENDOR_ID.set(data[0])
        self.var_NAME.set(data[1])
        self.var_DEPARTMENT.set(data[2])
        self.var_PURPOSE.set(data[3])
        self.var_VISITED_BY.set(data[4])
        self.var_VISIT_TYPE.set(data[5])
        self.var_DOB.set(data[6])
        self.var_GENDER.set(data[7])
        self.var_NUMBER.set(data[8])
        self.var_VENDOR_COMPANY.set(data[9])
        self.var_ADRESS.set(data[10])
        self.var_PHOTO.set(data[11])

####Clear details########
    def clear_fields(self):
        self.var_VENDOR_ID.set("")
        self.var_NAME.set("")
        self.var_DOB.set("")
        self.var_GENDER.set("Select")
        self.var_NUMBER.set("")
        self.var_VENDOR_COMPANY.set("")
        self.var_ADRESS.set("")
        self.var_PHOTO.set("")
        self.var_DEPARTMENT.set("Select Department")
        self.var_VISIT_TYPE.set("")
        self.var_PURPOSE.set("")
        self.var_VISITED_BY.set("")


######Udate function##########

    def update_vendor_data(self):
        if self.var_DEPARTMENT.get() == "Select Department" or self.var_NAME.get() == "" or self.var_VENDOR_ID.get() == "":
            messagebox.showerror("Error", "ALL fields are required!", parent=self.root)

        else:
            try:
                UPDATE = messagebox.askyesno("Update", "Do you want to make changes?")
                if UPDATE:
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="Sachin@1087",
                        database="vendor"
                    )
                    my_cursor = conn.cursor()

                    update_query = """
                        UPDATE vendor_details
                        SET 
                            NAME = %s,
                            DEPARTMENT = %s,
                            PURPOSE = %s,
                            `VISITED BY` = %s,
                            `VISIT TYPE` = %s,
                            DOB = %s,
                            GENDER = %s,
                            NUMBER = %s,
                            `VENDOR COMPANY` = %s,
                            ADRESS = %s,
                            PHOTO = %s
                        WHERE VENDOR_ID = %s
                    """

                    data = (
                        self.var_NAME.get(),
                        self.var_DEPARTMENT.get(),
                        self.var_PURPOSE.get(),
                        self.var_VISITED_BY.get(),
                        self.var_VISIT_TYPE.get(),
                        self.var_DOB.get(),
                        self.var_GENDER.get(),
                        self.var_NUMBER.get(),
                        self.var_VENDOR_COMPANY.get(),
                        self.var_ADRESS.get(),
                        self.var_PHOTO.get(),
                        self.var_VENDOR_ID.get()
                    )

                    my_cursor.execute(update_query, data)
                    conn.commit()
                    self.fetch_data()
                    conn.close()

                    messagebox.showinfo("Success", "Vendor details updated successfully.")
                    self.clear_fields() 
                else:
                    self.clear_fields() 

            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Error updating vendor details: {e}")

    def delete_detail(self):
        if self.var_VENDOR_ID.get()=="":
            messagebox.showerror("Error","Vendor_ID is must",parent = self.root)
        else:
            try:
                DELETE = messagebox.askyesno("DELETE", "Do you want to delete it?")
                if DELETE>0:
                    conn= mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="Sachin@1087",
                        database="vendor"
                    )
                    my_cursor = conn.cursor()
                    sql ="delete from vendor_details where VENDOR_ID =%s"
                    val=(self.var_VENDOR_ID.get(),)
                    my_cursor.execute(sql,val)

                else:
                    if not DELETE:
                        self.clear_fields()
                    
                conn.commit()
                self.fetch_data()
                conn.close()

                messagebox.showinfo("Success", "Vendor details updated successfully.")
                self.clear_fields()
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Error updating vendor details: {e}")
            

####GENERATE DATA SET AND TAKE A SAMPLE######
    def generate_dataset(self):
        if self.var_DEPARTMENT.get() == "Select Department" or self.var_NAME.get() == "" or self.var_VENDOR_ID.get() == "":
            messagebox.showerror("Error", "ALL fields are required!", parent=self.root)

        else:
            try:
                conn = mysql.connector.connect(
                host="localhost", user="root",password="Sachin@1087",database="vendor")
                my_cursor = conn.cursor()
                my_cursor.execute("select * from vendor_details")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                    
                    update_query = """
                        UPDATE vendor_details
                        SET 
                            NAME = %s,
                            DEPARTMENT = %s,
                            PURPOSE = %s,
                            `VISITED BY` = %s,
                            `VISIT TYPE` = %s,
                            DOB = %s,
                            GENDER = %s,
                            NUMBER = %s,
                            `VENDOR COMPANY` = %s,
                            ADRESS = %s,
                            PHOTO = %s
                        WHERE VENDOR_ID = %s
                    """

                    data = (
                        self.var_NAME.get(),
                        self.var_DEPARTMENT.get(),
                        self.var_PURPOSE.get(),
                        self.var_VISITED_BY.get(),
                        self.var_VISIT_TYPE.get(),
                        self.var_DOB.get(),
                        self.var_GENDER.get(),
                        self.var_NUMBER.get(),
                        self.var_VENDOR_COMPANY.get(),
                        self.var_ADRESS.get(),
                        self.var_PHOTO.get(),
                        self.var_VENDOR_ID.get()==str(id+1)
                    )

                    my_cursor.execute(update_query, data)
                    self.fetch_data()
                    self.clear_fields() 
                    conn.commit()
                    conn.close()
#====LOAD PREDEFINED DATA ON FACE FRANTALS FROM OPEN CV

                    face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                    def face_cropped(img):
                        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                        faces=face_classifier.detectMultiScale(gray,1.3,5)
                        #scalling factor= 1.3
                        #minimum Neighbor = 5

                        for(x,y,w,h) in faces:
                            face_cropped = img[y:y+h,x:x+w]
                            return face_cropped
                        
                    cap = cv2.VideoCapture(0)
                     
                    img_id=0
                    while True:
                        ret,my_Frame=cap.read()
                        if face_cropped(my_Frame) is not NONE:
                            img_id+=1
                            face = cv2.resize(face_cropped(my_Frame),(200,200))
                            face =cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                            file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
                            cv2.imwrite(file_name_path,face)
                            cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,0,255),2)
                            cv2.imshow("croped face",face)

                        if cv2.waitKey(1)==13 or int(img_id)==100:
                            break
                    cap.release()
                    cv2.destroyAllWindows()
                    messagebox.showinfo("Result","Dataset has been completed!!!")
            except Exception  as e:
                messagebox.showerror("Error", f"Error updating vendor details: {e}")
                



if __name__ == "__main__":
    root = Tk()
    obj = Vendor_details(root)
    root.mainloop()
