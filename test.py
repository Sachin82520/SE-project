from tkinter import *
from PIL import Image, ImageTk
from vendor import Vendor_details
from train import TrainDataApp
from face_recogniton import face_detector
import os

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        self.root.title("Vendor Attendance System")

        # Background
        img = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\Background.jpg")
        img = img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        background = Label(self.root, image=self.photoimg)
        background.place(x=0, y=0, width=screen_width, height=screen_height)

        # Title
        title_lbl = Label(
            self.root,
            text="VENDOR ATTENDANCE TRACKER",
            font=("Arial", 36, "bold"),
            bg="#002b36",
            fg="white"
        )
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

        # Buttons Frame
        btn_frame = Frame(self.root, bg="#002b36")
        btn_frame.place(relx=0.5, rely=0.5, anchor="center")

        btn_style = {
            "font": ("Helvetica", 14, "bold"),
            "bg": "#005f73",
            "fg": "white",
            "width": 25,
            "height": 2,
            "bd": 0,
            "cursor": "hand2",
            "activebackground": "#0a9396",
            "activeforeground": "white"
        }

        Button(btn_frame, text="Vendor Details", command=self.vendor_details, **btn_style).grid(row=0, column=0, padx=20, pady=10)
        Button(btn_frame, text="Face Detector", command=self.face_detector, **btn_style).grid(row=1, column=0, padx=20, pady=10)
        Button(btn_frame, text="Train Data", command=self.TrainDataApp, **btn_style).grid(row=2, column=0, padx=20, pady=10)
        Button(btn_frame, text="Open Photo Folder", command=self.open_folder, **btn_style).grid(row=3, column=0, padx=20, pady=10)
        Button(btn_frame, text="Exit", command=self.root.quit, bg="#ae2012", fg="white", font=("Helvetica", 14, "bold"), width=25, height=2, bd=0).grid(row=4, column=0, padx=20, pady=20)

    #### Functions ####
    def vendor_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Vendor_details(self.new_window)

    def TrainDataApp(self):
        self.new_window = Toplevel(self.root)
        self.app = TrainDataApp(self.new_window)

    def face_detector(self):
        self.new_window = Toplevel(self.root)
        self.app = face_detector(self.new_window)

    def open_folder(self):
        os.startfile("data")

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
