import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import os

from colorize_model import colorize_blackwhite_image
from domain_utils import colorize_sketch, colorize_infrared_satellite

input_path = None
original_img = None
output_img = None

def cv_to_tk(cv_img, size=(350, 350)):
    img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(img_rgb)
    pil_img.thumbnail(size)
    return ImageTk.PhotoImage(pil_img)

def upload_image():
    global input_path, original_img, output_img
    file_path = filedialog.askopenfilename(
        title="Select Input Image",
        initialdir="input",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )

    if not file_path:
        return

    input_path = file_path
    img = cv2.imread(file_path)
    if img is None:
        messagebox.showerror("Error", "Could not load image.")
        return

    original_img = img
    output_img = None
    show_original(img)
    output_label.config(image="")
    output_label.image = None
    status_label.config(text="Image uploaded successfully.")

def generate_output():
    global original_img, output_img, input_path

    if input_path is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    domain = domain_var.get()

    try:
        if domain == "Black-and-White Photo":
            original_img, output_img = colorize_blackwhite_image(input_path)
        elif domain == "Sketch":
            original_img, output_img = colorize_sketch(input_path)
        elif domain == "Infrared / Satellite":
            original_img, output_img = colorize_infrared_satellite(input_path)
        else:
            messagebox.showerror("Error", "Invalid domain selected.")
            return

        show_original(original_img)
        show_output(output_img)
        status_label.config(text=f"Colorization completed for domain: {domain}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def save_output():
    global output_img

    if output_img is None:
        messagebox.showwarning("Warning", "No output image to save.")
        return

    file_path = filedialog.asksaveasfilename(
        title="Save Output Image",
        initialdir="output",
        defaultextension=".jpg",
        filetypes=[("JPG file", "*.jpg"), ("PNG file", "*.png")]
    )

    if not file_path:
        return

    cv2.imwrite(file_path, output_img)
    status_label.config(text="Output image saved successfully.")

def show_original(img):
    tk_img = cv_to_tk(img)
    original_label.config(image=tk_img)
    original_label.image = tk_img

def show_output(img):
    tk_img = cv_to_tk(img)
    output_label.config(image=tk_img)
    output_label.image = tk_img

root = tk.Tk()
root.title("Cross-Domain Image Colorization")
root.geometry("1000x720")
root.configure(bg="#f2f2f2")

title_label = tk.Label(
    root,
    text="Cross-Domain Image Colorization",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2",
    fg="#222222"
)
title_label.pack(pady=15)

control_frame = tk.Frame(root, bg="#f2f2f2")
control_frame.pack(pady=10)

btn_upload = tk.Button(control_frame, text="Upload Image", width=18, bg="#4CAF50", fg="white", command=upload_image)
btn_upload.grid(row=0, column=0, padx=8)

btn_generate = tk.Button(control_frame, text="Generate Output", width=18, bg="#2196F3", fg="white", command=generate_output)
btn_generate.grid(row=0, column=1, padx=8)

btn_save = tk.Button(control_frame, text="Save Output", width=18, bg="#9C27B0", fg="white", command=save_output)
btn_save.grid(row=0, column=2, padx=8)

btn_exit = tk.Button(control_frame, text="Exit", width=18, bg="#F44336", fg="white", command=root.destroy)
btn_exit.grid(row=0, column=3, padx=8)

domain_frame = tk.Frame(root, bg="#f2f2f2")
domain_frame.pack(pady=10)

domain_text = tk.Label(domain_frame, text="Select Domain:", font=("Arial", 12, "bold"), bg="#f2f2f2")
domain_text.grid(row=0, column=0, padx=5)

domain_var = tk.StringVar()
domain_var.set("Black-and-White Photo")

domain_options = ["Black-and-White Photo", "Sketch", "Infrared / Satellite"]
domain_menu = tk.OptionMenu(domain_frame, domain_var, *domain_options)
domain_menu.config(width=20)
domain_menu.grid(row=0, column=1, padx=5)

image_frame = tk.Frame(root, bg="#f2f2f2")
image_frame.pack(pady=20)

original_text = tk.Label(image_frame, text="Original Image", font=("Arial", 14, "bold"), bg="#f2f2f2")
original_text.grid(row=0, column=0, pady=10)

output_text = tk.Label(image_frame, text="Colorized Output", font=("Arial", 14, "bold"), bg="#f2f2f2")
output_text.grid(row=0, column=1, pady=10)

original_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
original_label.grid(row=1, column=0, padx=20)

output_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
output_label.grid(row=1, column=1, padx=20)

status_label = tk.Label(
    root,
    text="Upload an image and choose a domain to start.",
    font=("Arial", 10),
    bg="#f2f2f2",
    fg="#333333"
)
status_label.pack(pady=10)

root.mainloop()