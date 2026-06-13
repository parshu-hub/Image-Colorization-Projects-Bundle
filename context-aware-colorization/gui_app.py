import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
from colorize_model import colorize_image

input_path = None
original_img = None
colorized_img = None

def cv_to_tk(cv_img, size=(350, 350)):
    img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(img_rgb)
    pil_img.thumbnail(size)
    return ImageTk.PhotoImage(pil_img)

def upload_image():
    global input_path, original_img, colorized_img

    file_path = filedialog.askopenfilename(
        title="Select Grayscale Image",
        initialdir="input",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )

    if not file_path:
        return

    input_path = file_path
    original_img = cv2.imread(file_path)

    if original_img is None:
        messagebox.showerror("Error", "Could not load image.")
        return

    colorized_img = None
    show_original(original_img)
    colorized_label.config(image="")
    colorized_label.image = None
    status_label.config(text="Image uploaded successfully.")

def generate_colorization():
    global input_path, original_img, colorized_img

    if input_path is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    try:
        original_img, colorized_img = colorize_image(input_path)
        show_original(original_img)
        show_colorized(colorized_img)
        status_label.config(text="Colorization completed successfully.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def save_output():
    global colorized_img

    if colorized_img is None:
        messagebox.showwarning("Warning", "No colorized image to save.")
        return

    file_path = filedialog.asksaveasfilename(
        title="Save Colorized Output",
        initialdir="output",
        defaultextension=".jpg",
        filetypes=[("JPG file", "*.jpg"), ("PNG file", "*.png")]
    )

    if not file_path:
        return

    cv2.imwrite(file_path, colorized_img)
    status_label.config(text="Output image saved successfully.")

def show_original(img):
    tk_img = cv_to_tk(img)
    original_label.config(image=tk_img)
    original_label.image = tk_img

def show_colorized(img):
    tk_img = cv_to_tk(img)
    colorized_label.config(image=tk_img)
    colorized_label.image = tk_img

root = tk.Tk()
root.title("Context Aware Colorization of Complex Scenes")
root.geometry("950x680")
root.configure(bg="#f3f3f3")

title_label = tk.Label(
    root,
    text="Context Aware Colorization of Complex Scenes",
    font=("Arial", 18, "bold"),
    bg="#f3f3f3",
    fg="#222222"
)
title_label.pack(pady=15)

button_frame = tk.Frame(root, bg="#f3f3f3")
button_frame.pack(pady=10)

btn_upload = tk.Button(
    button_frame,
    text="Upload Image",
    width=20,
    bg="#4CAF50",
    fg="white",
    command=upload_image
)
btn_upload.grid(row=0, column=0, padx=10)

btn_generate = tk.Button(
    button_frame,
    text="Generate Colorized Output",
    width=22,
    bg="#2196F3",
    fg="white",
    command=generate_colorization
)
btn_generate.grid(row=0, column=1, padx=10)

btn_save = tk.Button(
    button_frame,
    text="Save Output",
    width=20,
    bg="#9C27B0",
    fg="white",
    command=save_output
)
btn_save.grid(row=0, column=2, padx=10)

btn_exit = tk.Button(
    button_frame,
    text="Exit",
    width=20,
    bg="#F44336",
    fg="white",
    command=root.destroy
)
btn_exit.grid(row=0, column=3, padx=10)

image_frame = tk.Frame(root, bg="#f3f3f3")
image_frame.pack(pady=20)

original_text = tk.Label(
    image_frame,
    text="Original Image",
    font=("Arial", 14, "bold"),
    bg="#f3f3f3"
)
original_text.grid(row=0, column=0, pady=10)

colorized_text = tk.Label(
    image_frame,
    text="Colorized Output",
    font=("Arial", 14, "bold"),
    bg="#f3f3f3"
)
colorized_text.grid(row=0, column=1, pady=10)

original_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
original_label.grid(row=1, column=0, padx=20)

colorized_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
colorized_label.grid(row=1, column=1, padx=20)

status_label = tk.Label(
    root,
    text="Upload a grayscale image to start.",
    font=("Arial", 10),
    bg="#f3f3f3",
    fg="#333333"
)
status_label.pack(pady=10)

root.mainloop()