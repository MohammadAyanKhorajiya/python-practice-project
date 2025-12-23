from itertools import cycle
from PIL import Image, ImageTk
import tkinter as tk

root = tk.Tk()
root.title("Image Slideshow")
root.geometry("800x600")

image_files = [
    r"C:\Users\admin\OneDrive\Pictures\pr5-2.jpg",
    r"C:\Users\admin\OneDrive\Pictures\pr5-3.jpg",
    r"C:\Users\admin\OneDrive\Pictures\pr5-5.jpg",
    r"C:\Users\admin\OneDrive\Pictures\pr5-4.jpg",
]

image_size = (800, 600)

images = [
    ImageTk.PhotoImage(Image.open(path).resize(image_size))
    for path in image_files
]

slideshow = cycle(images)

label = tk.Label(root)
label.pack()

def update_image():
    photo = next(slideshow)
    label.config(image=photo)
    label.image = photo   # reference giữna mandatory
    root.after(2000, update_image)  # 2 seconds

def start_slideshow():
    update_image()

play_button = tk.Button(root, text="Start Slideshow", command=start_slideshow)
play_button.pack()

root.mainloop()
