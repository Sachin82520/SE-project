from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np
import subprocess
import platform


class TrainDataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Photo Train System")

        # Fullscreen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")

        # Background Image
        bg_img = Image.open("assests/Background.jpg")
        bg_img = bg_img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, width=screen_width, height=screen_height)

        # Title
        title_lbl = Label(
            self.root,
            text="PHOTO TRAIN SYSTEM",
            font=("Times New Roman", 36, "bold"),
            bg="#00353f",
            fg="white",
            padx=10,
            pady=10
        )
        title_lbl.place(x=0, y=0, width=screen_width, height=80)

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

        # === TRAIN Button ===
        train_button = Button(
            self.root,
            text="PHOTO TRAIN",
            command=self.train_classifier,
            font=("Helvetica", 10, "bold"),
            bg="#DB0B0B",
            fg="white"
        )
        train_button.place(x=50, y=300, width=150, height=30)

    # === Open the photos folder ===
    def open_folder(self):
        folder_path ="data"
        if not os.path.exists(folder_path):
            messagebox.showerror("Error", f"Folder '{folder_path}' not found!")
            return

        # Open folder according to OS
        try:
            if platform.system() == "Windows":
                os.startfile(folder_path)
            elif platform.system() == "Darwin":  # macOS
                subprocess.Popen(["open", folder_path])
            else:  # Linux
                subprocess.Popen(["xdg-open", folder_path])
        except Exception as e:
            messagebox.showerror("Error", f"Could not open folder: {e}")

    # === Train classifier ===
    def train_classifier(self):
        data_dir = "data"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Data folder does not exist!")
            return

        # Collect all file paths
        image_paths = [os.path.join(data_dir, file)
                       for file in os.listdir(data_dir)
                       if file.endswith(".jpg") or file.endswith(".png")]

        faces = []
        ids = []

        for image_path in image_paths:
            try:
                img = Image.open(image_path).convert("L")  # Grayscale
                image_np = np.array(img, "uint8")
                id = int(os.path.split(image_path)[1].split(".")[1])  # e.g., user.1.jpg

                faces.append(image_np)
                ids.append(id)

                cv2.imshow("Training", image_np)
                cv2.waitKey(1)
            except Exception as e:
                print(f"Skipping {image_path}: {e}")

        cv2.destroyAllWindows()

        if not faces or not ids:
            messagebox.showwarning("Warning", "No valid training images found.")
            return

        # Train and save
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, np.array(ids))
        clf.write("classifier.xml")
        messagebox.showinfo("Result", "Training completed successfully!")


if __name__ == "__main__":
    root = Tk()
    app = TrainDataApp(root)
    root.mainloop()
