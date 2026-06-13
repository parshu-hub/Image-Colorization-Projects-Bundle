import cv2
import numpy as np

def colorize_sketch(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError("Could not load sketch image.")

    color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

    h, w = img.shape
    overlay = np.zeros((h, w, 3), dtype=np.uint8)

    overlay[:, :, 2] = cv2.normalize(img, None, 50, 200, cv2.NORM_MINMAX)
    overlay[:, :, 1] = cv2.normalize(img, None, 30, 180, cv2.NORM_MINMAX)
    overlay[:, :, 0] = cv2.normalize(img, None, 20, 150, cv2.NORM_MINMAX)

    result = cv2.addWeighted(color, 0.4, overlay, 0.6, 0)
    original = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    return original, result

def colorize_infrared_satellite(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError("Could not load infrared/satellite image.")

    colored = cv2.applyColorMap(img, cv2.COLORMAP_JET)
    original = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    return original, colored