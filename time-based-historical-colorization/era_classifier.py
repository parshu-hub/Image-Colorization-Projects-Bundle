import cv2
import numpy as np

def predict_era(image_path):
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        return "1950s"

    mean_brightness = np.mean(image)
    contrast = np.std(image)

    if mean_brightness < 90 and contrast < 40:
        return "1900s"
    elif mean_brightness < 110 and contrast < 55:
        return "1930s"
    elif mean_brightness < 140:
        return "1950s"
    else:
        return "1970s"