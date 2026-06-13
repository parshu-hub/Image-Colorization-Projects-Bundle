import cv2
import numpy as np

def apply_color_to_roi(gray_img, roi, color_bgr):
    x, y, w, h = roi
    roi_gray = gray_img[y:y+h, x:x+w]

    if len(gray_img.shape) == 2:
        color_img = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    else:
        color_img = gray_img.copy()

    b, g, r = color_bgr

    color_layer = np.zeros((h, w, 3), dtype=np.uint8)
    color_layer[:, :] = (b, g, r)

    blended = cv2.addWeighted(cv2.cvtColor(roi_gray, cv2.COLOR_GRAY2BGR), 0.4, color_layer, 0.6, 0)
    color_img[y:y+h, x:x+w] = blended

    return color_img