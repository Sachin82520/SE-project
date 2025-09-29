from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

# from vendor import v
#from tkcalendar import DateEntry


class attendance:
    def __init__(self, root):
        self.root = root

        # Set full-screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        self.root.title("Attendance management System")
        

        # Load and resize image to fit full screen
        img = Image.open(r"C:\Users\sachin\Downloads\Image_fol_project\Background.jpg")
        img = img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        # Place the image as a background
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=screen_width, height=screen_height)

        title_lbl = Label(
            self.root,
            text="ATTENDANCE MANAGEMENT SYSTEM",
            font=("Times New Roman", 36, "bold"),
            bg="#00353f",     # Deep teal (slightly richer than the background)
            fg="white",       # White text for contrast
            padx=10, pady=10
        )

        # Position it at the top, centered horizontally
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

        
        main_frame = Frame(self.root,bg='white', bd=0,relief="flat")
        main_frame.place(x=0, y=80, relwidth=1.0, height=7)

        

        #left lable
        vendor_data= LabelFrame(self.root,bd=2,relief=RIDGE)
        vendor_data.place(x=4,y=90,width=screen_width,height=550)

        # right label frame
        action_frame = LabelFrame(self.root,bd=2,relief=RIDGE)
        action_frame.place(x=0,y=90,width=120,height=550)

        # Details frame
        action_frame = LabelFrame(self.root,bd=2,relief=RIDGE)
        action_frame.place(x=120,y=90,width=screen_width-121,height=50)

        save_btn = Button(action_frame,text="Data",width=10, font=("Times New Roman", 12, "bold"),bg="Black",fg="white")
        save_btn.grid(row=0,column=6)


if __name__ == "__main__":
    root = Tk()
    obj = attendance(root)
    root.mainloop()

