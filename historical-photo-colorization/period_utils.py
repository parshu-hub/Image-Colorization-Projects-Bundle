import cv2
import numpy as np

def apply_1920s_palette(img):
    img = img.astype(np.float32)
    b, g, r = cv2.split(img)
    r = np.clip(r * 1.05, 0, 255)
    g = np.clip(g * 0.98, 0, 255)
    b = np.clip(b * 0.90, 0, 255)
    merged = cv2.merge([b, g, r])
    merged = cv2.convertScaleAbs(merged, alpha=0.95, beta=8)
    return merged

def apply_ww2_palette(img):
    img = img.astype(np.float32)
    b, g, r = cv2.split(img)
    r = np.clip(r * 0.95, 0, 255)
    g = np.clip(g * 1.00, 0, 255)
    b = np.clip(b * 0.88, 0, 255)
    merged = cv2.merge([b, g, r])
    merged = cv2.convertScaleAbs(merged, alpha=0.92, beta=4)
    return merged

def apply_period_palette(img, period):
    if period == "1920s":
        return apply_1920s_palette(img)
    elif period == "WW2":
        return apply_ww2_palette(img)
    return img