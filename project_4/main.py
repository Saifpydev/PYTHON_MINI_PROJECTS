import tkinter as tk
import time
from PIL import Image, ImageTk

# Main Window
root = tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("900x900")

# List of Image Paths
image_paths = [
    r"c:\Users\Saif\Desktop\Album\pic1.jpeg",
    r"c:\Users\Saif\Desktop\Album\pic2.jpeg",
    r"c:\Users\Saif\Desktop\Album\pic3.jpeg",
    r"c:\Users\Saif\Desktop\Album\pic4.jpg",
    r"c:\Users\Saif\Desktop\Album\pic5.jpg"
]
images = []
image_size = (700, 700)
for path in image_paths:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img)  # Adding each image in the list


# Convert PIL Images into Tkinter Compatible Image

final_image = []
for img in images:
    photo = ImageTk.PhotoImage(img)    
    final_image.append(photo)

# Lable widget to keep photoo
image_lable = tk.Label(root)
image_lable.pack(pady=30)


# Slideshow Function
def start_slideshow():
    for photo in final_image:
        image_lable.config(image=photo)
        image_lable.image = photo
        root.update()
        time.sleep(2)

# Butoon 
play_button = tk.Button(
    root,
    text = "Play the Slideshow",
    font = ("Arial", 17),
    command = start_slideshow
)

play_button.pack(pady=40)

root.mainloop()




