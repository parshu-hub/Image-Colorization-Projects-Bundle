import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.colorchooser import askcolor
from PIL import Image, ImageTk
import cv2
import numpy as np
import os

IMAGE_FILE = "1000112201.jpg"

gray_img = None
base_img = None
output_img = None
selected_color = (255, 0, 0)

def load_default_image():
    global gray_img, base_img, output_img

    if not os.path.exists(IMAGE_FILE):
        messagebox.showerror("Error", f"{IMAGE_FILE} not found in project folder.")
        return

    gray_img = cv2.imread(IMAGE_FILE, cv2.IMREAD_GRAYSCALE)

    if gray_img is None:
        messagebox.showerror("Error", "Could not load the grayscale image.")
        return

    base_img = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    output_img = base_img.copy()
    display_image(output_img)
    status_label.config(text=f"Loaded image: {IMAGE_FILE}")

def upload_image():
    global gray_img, base_img, output_img

    file_path = filedialog.askopenfilename(
        title="Select Grayscale Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )

    if not file_path:
        return

    gray_img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)

    if gray_img is None:
        messagebox.showerror("Error", "Could not open selected image.")
        return

    base_img = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    output_img = base_img.copy()
    display_image(output_img)
    status_label.config(text=f"Uploaded image: {os.path.basename(file_path)}")

def display_image(cv_img):
    img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(img_rgb)
    pil_img.thumbnail((520, 360))
    tk_img = ImageTk.PhotoImage(pil_img)

    image_label.config(image=tk_img)
    image_label.image = tk_img

def set_preset_color(color_name):
    global selected_color

    preset_colors = {
        "Sky Blue": (255, 180, 80),
        "Water Blue": (220, 120, 40),
        "Grass Green": (60, 170, 60),
        "Building Brown": (80, 120, 170),
        "Warm Gray": (140, 140, 140),
        "Sunset Orange": (40, 120, 230)
    }

    selected_color = preset_colors[color_name]

    b, g, r = selected_color
    color_preview.config(
        bg=f"#{r:02x}{g:02x}{b:02x}",
        text=f"{color_name}: RGB({r}, {g}, {b})"
    )
    status_label.config(text=f"Selected preset color: {color_name}")

def choose_custom_color():
    global selected_color

    color = askcolor(title="Choose Custom Colour")
    if color[0] is None:
        return

    r, g, b = map(int, color[0])
    selected_color = (b, g, r)

    color_preview.config(
        bg=f"#{r:02x}{g:02x}{b:02x}",
        text=f"Custom: RGB({r}, {g}, {b})"
    )
    status_label.config(text="Selected custom color.")

def colorize_region():
    global gray_img, output_img

    if gray_img is None:
        messagebox.showwarning("Warning", "Please load an image first.")
        return

    temp = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    roi = cv2.selectROI("Select Region", temp, fromCenter=False, showCrosshair=True)
    cv2.destroyAllWindows()

    if roi == (0, 0, 0, 0):
        status_label.config(text="No region selected.")
        return

    x, y, w, h = roi

    roi_gray = gray_img[y:y+h, x:x+w]
    roi_bgr = cv2.cvtColor(roi_gray, cv2.COLOR_GRAY2BGR)

    color_layer = np.zeros((h, w, 3), dtype=np.uint8)
    color_layer[:, :] = selected_color

    blended = cv2.addWeighted(roi_bgr, 0.45, color_layer, 0.55, 0)

    output_img = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    output_img[y:y+h, x:x+w] = blended

    display_image(output_img)
    status_label.config(text="Region colorized successfully.")

def reset_image():
    global output_img, base_img

    if base_img is None:
        return

    output_img = base_img.copy()
    display_image(output_img)
    status_label.config(text="Image reset.")

def save_output():
    global output_img

    if output_img is None:
        messagebox.showwarning("Warning", "No colorized image to save.")
        return

    file_path = filedialog.asksaveasfilename(
        title="Save Output Image",
        defaultextension=".jpg",
        filetypes=[("JPG file", "*.jpg"), ("PNG file", "*.png")]
    )

    if not file_path:
        return

    success = cv2.imwrite(file_path, output_img)

    if success:
        messagebox.showinfo("Saved", "Colorized image saved successfully.")
        status_label.config(text="Output image saved.")
    else:
        messagebox.showerror("Error", "Failed to save image.")

root = tk.Tk()
root.title("Conditional Image Colorization")
root.geometry("700x760")
root.configure(bg="#f0f0f0")

title_label = tk.Label(
    root,
    text="Conditional Image Colorization",
    font=("Arial", 20, "bold"),
    bg="#f0f0f0",
    fg="#222222"
)
title_label.pack(pady=15)

btn_load_default = tk.Button(root, text="Load Given Image", width=28, bg="#4CAF50", fg="white", command=load_default_image)
btn_load_default.pack(pady=6)

btn_upload = tk.Button(root, text="Upload Another Grayscale Image", width=28, bg="#009688", fg="white", command=upload_image)
btn_upload.pack(pady=6)

preset_frame = tk.LabelFrame(root, text="Choose Preset Colour", padx=10, pady=10, bg="#f0f0f0", font=("Arial", 11, "bold"))
preset_frame.pack(pady=10)

tk.Button(preset_frame, text="Sky Blue", width=16, command=lambda: set_preset_color("Sky Blue")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(preset_frame, text="Water Blue", width=16, command=lambda: set_preset_color("Water Blue")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(preset_frame, text="Grass Green", width=16, command=lambda: set_preset_color("Grass Green")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(preset_frame, text="Building Brown", width=16, command=lambda: set_preset_color("Building Brown")).grid(row=1, column=1, padx=5, pady=5)
tk.Button(preset_frame, text="Warm Gray", width=16, command=lambda: set_preset_color("Warm Gray")).grid(row=2, column=0, padx=5, pady=5)
tk.Button(preset_frame, text="Sunset Orange", width=16, command=lambda: set_preset_color("Sunset Orange")).grid(row=2, column=1, padx=5, pady=5)

btn_custom = tk.Button(root, text="Pick Custom Colour", width=28, bg="#3F51B5", fg="white", command=choose_custom_color)
btn_custom.pack(pady=8)

color_preview = tk.Label(
    root,
    text="Current Colour",
    bg="#ff0000",
    fg="white",
    width=28,
    font=("Arial", 11, "bold")
)
color_preview.pack(pady=8)

btn_region = tk.Button(root, text="Select Region and Apply Colour", width=28, bg="#FF9800", fg="white", command=colorize_region)
btn_region.pack(pady=8)

btn_reset = tk.Button(root, text="Reset Image", width=28, bg="#795548", fg="white", command=reset_image)
btn_reset.pack(pady=8)

btn_save = tk.Button(root, text="Save Output", width=28, bg="#9C27B0", fg="white", command=save_output)
btn_save.pack(pady=8)

btn_exit = tk.Button(root, text="Exit", width=28, bg="#F44336", fg="white", command=root.destroy)
btn_exit.pack(pady=8)

image_label = tk.Label(root, bg="#d9d9d9", width=520, height=360)
image_label.pack(pady=15)

status_label = tk.Label(
    root,
    text="Click 'Load Given Image' to start.",
    font=("Arial", 10),
    bg="#f0f0f0",
    fg="#333333"
)
status_label.pack(pady=10)

root.mainloop()