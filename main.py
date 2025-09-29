from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from vendor import Vendor_details
import os
from train import TrainDataApp
from face_recogniton import face_detector
class Face_Recognition_System:
    def __init__(self, root):
        self.root = root

        # Set full-screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        self.root.title("Face Recognition System")

        # Load and resize image to fit full screen
        img = Image.open("assests/Background.jpg")
        img = img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        # Place the image as a background
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=screen_width, height=screen_height)


        title_lbl = Label(
            self.root,
            text="VENDOR ATTENDANCE TRACKER",
            font=("Times New Roman", 36, "bold"),
            bg="#00353f",     # Deep teal (slightly richer than the background)
            fg="white",       # White text for contrast
            padx=10, pady=10
        )

        # Position it at the top, centered horizontally
        title_lbl.place(x=0, y=0, width=screen_width, height=80)



                #  VANDER DETAILS
        img_b1 = Image.open("assests/Vendor_details.png")
        img_b1 = img_b1.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_b1 = ImageTk.PhotoImage(img_b1)

        # Transparent-style button with image only (no borders, flat style)
        b1 = Button(
            self.root,  # Use root to position freely; img is your background
            image=self.photoimg_b1,
            command=self.vendor_details,
            cursor="hand2",      # Hand cursor on hover
            bg="#012b36",        # Match the dark background
            activebackground="#012b36"
        )
        b1.place(x=200, y=150, width=200, height=200)
        
        # === Optional Text Label Under the Button ===
        b1_text = Button(
            self.root,
            text="VENDORS DETAILS",
            command=self.vendor_details,
            font=("Helvetica", 10, "bold"),
            bg="#012b36",
            fg="white"
        )
        b1_text.place(x=200, y=349, width=200, height=30)


        #FACE DETECTION
        
        img_b2 = Image.open("assests/face_detection.jpeg")
        img_b2 = img_b2.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_b2 = ImageTk.PhotoImage(img_b2)

        
        b2 = Button(
            self.root,  
            image=self.photoimg_b2,
            command=self.face_detector,
            cursor="hand2",      # Hand cursor on hover
            bg="#012b36",        # Match the dark background
            activebackground="#012b36"
        )
        b2.place(x=500, y=150, width=200, height=200)
        
        
        b2_text = Button(
            self.root,
            command=self.face_detector,
            text="FACE DETECTOR",
            font=("Helvetica", 10, "bold"),
            bg="#012b36",
            fg="white"
        )
        b2_text.place(x=500, y=349, width=200, height=30)

# === PHOTOS Button with Image ===
        img_photos = Image.open("assests/photo_folder.jpg")
        img_photos = img_photos.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_b5 = ImageTk.PhotoImage(img_photos)

        photo_button = Button(
            self.root,
            image=self.photoimg_b5,
            command=self.open_folder,
            cursor="hand2",
            bg="#012b36",
            activebackground="#012b36",
            borderwidth=0
        )
        photo_button.place(x=650, y=400, width=200, height=200)

        photo_label = Button(
            self.root,
            text="PHOTOS",
            command=self.open_folder,
            font=("Helvetica", 10, "bold"),
            bg="#012b36",
            fg="white"
        )
        photo_label.place(x=650, y=600, width=200, height=30)
    


        #ATTENDNCE
        
        img_b3 = Image.open("assests/attendance.png")
        img_b3 = img_b3.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_b3 = ImageTk.PhotoImage(img_b3)

        
        b3 = Button(
            self.root,  
            image=self.photoimg_b3,
            borderwidth=0,
            highlightthickness=0,
            cursor="hand2",      # Hand cursor on hover
            bg="#012b36",        # Match the dark background
            activebackground="#012b36"
        )
        b3.place(x=800, y=150, width=200, height=200)
        
        
        b3_text = Button(
            self.root,
            text="ATTENDANCE",
            font=("Helvetica", 10, "bold"),
            bg="#012b36",
            fg="white"
        )
        b3_text.place(x=800, y=349, width=200, height=30)

        
        #TRAIN DATA

        
        img_b4 = Image.open("assests/Trianning_photo.jpg")
        img_b4 = img_b4.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_b4 = ImageTk.PhotoImage(img_b4)

        # Transparent-style button with image only (no borders, flat style)
        b4 = Button(
            self.root,  # Use root to position freely; img is your background
            image=self.photoimg_b4,
            command=self.TrainDataApp,
            cursor="hand2",      # Hand cursor on hover
            bg="#012b36",        # Match the dark background
            activebackground="#012b36"
        )
        b4.place(x=350, y=400, width=200, height=200)
        
        # === Optional Text Label Under the Button ===
        b4_text = Button(
            self.root,
            text="TRAIN DATA",
            font=("Helvetica", 10, "bold"),
            bg="#012b36",
            fg="white"
        )
        b4_text.place(x=350, y=600, width=200, height=30)






               #  EXIT 
        
       
        b6_text = Button(
            self.root,
            text="✕",  
            font=("Helvetica", 12, "bold"),
            bg="#045e5e",  
            fg="white",
            activebackground="#033c3c",
            activeforeground="white",
            relief=FLAT,
            cursor="hand2",
            borderwidth=0
        )
        b6_text.place(relx=1.0, x=-30, y=10, anchor="ne", width=30, height=30)
        b6_text.configure(highlightthickness=0)



   



##########Fuction button########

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
