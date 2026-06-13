import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2

from colorize_model import colorize_image
from palette_utils import apply_era_palette
from era_classifier import predict_era

input_path = None
original_img = None
base_colorized_img = None
final_img = None

def cv_to_tk(cv_img, size=(350, 350)):
    img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(img_rgb)
    pil_img.thumbnail(size)
    return ImageTk.PhotoImage(pil_img)

def upload_image():
    global input_path, original_img, base_colorized_img, final_img

    file_path = filedialog.askopenfilename(
        title="Select Historical Grayscale Image",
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

    base_colorized_img = None
    final_img = None

    predicted_era = predict_era(file_path)
    era_var.set(predicted_era)
    predicted_label.config(text=f"Predicted Era: {predicted_era}")

    show_original(original_img)
    output_label.config(image="")
    output_label.image = None
    status_label.config(text="Image uploaded successfully.")

def generate_output():
    global input_path, original_img, base_colorized_img, final_img

    if input_path is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    try:
        original_img, base_colorized_img = colorize_image(input_path)
        selected_era = era_var.get()
        final_img = apply_era_palette(base_colorized_img, selected_era)

        show_original(original_img)
        show_output(final_img)
        status_label.config(text=f"Colorization completed for era: {selected_era}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def save_output():
    global final_img

    if final_img is None:
        messagebox.showwarning("Warning", "No output image to save.")
        return

    file_path = filedialog.asksaveasfilename(
        title="Save Time-Based Colorized Output",
        initialdir="output",
        defaultextension=".jpg",
        filetypes=[("JPG file", "*.jpg"), ("PNG file", "*.png")]
    )

    if not file_path:
        return

    cv2.imwrite(file_path, final_img)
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
root.title("Time-Based Historical Image Colorization")
root.geometry("1000x720")
root.configure(bg="#f2f2f2")

title_label = tk.Label(
    root,
    text="Time-Based Historical Image Colorization",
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

era_frame = tk.Frame(root, bg="#f2f2f2")
era_frame.pack(pady=10)

era_text = tk.Label(era_frame, text="Select Era:", font=("Arial", 12, "bold"), bg="#f2f2f2")
era_text.grid(row=0, column=0, padx=5)

era_var = tk.StringVar()
era_var.set("1950s")

era_options = ["1900s", "1930s", "1950s", "1970s"]
era_menu = tk.OptionMenu(era_frame, era_var, *era_options)
era_menu.config(width=12)
era_menu.grid(row=0, column=1, padx=5)

predicted_label = tk.Label(
    era_frame,
    text="Predicted Era: Not Detected",
    font=("Arial", 12),
    bg="#f2f2f2",
    fg="#333333"
)
predicted_label.grid(row=0, column=2, padx=20)

image_frame = tk.Frame(root, bg="#f2f2f2")
image_frame.pack(pady=20)

original_text = tk.Label(image_frame, text="Original Image", font=("Arial", 14, "bold"), bg="#f2f2f2")
original_text.grid(row=0, column=0, pady=10)

output_text = tk.Label(image_frame, text="Time-Based Colorized Output", font=("Arial", 14, "bold"), bg="#f2f2f2")
output_text.grid(row=0, column=1, pady=10)

original_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
original_label.grid(row=1, column=0, padx=20)

output_label = tk.Label(image_frame, bg="#dddddd", width=350, height=350)
output_label.grid(row=1, column=1, padx=20)

status_label = tk.Label(
    root,
    text="Upload a historical grayscale image to start.",
    font=("Arial", 10),
    bg="#f2f2f2",
    fg="#333333"
)
status_label.pack(pady=10)

root.mainloop()