import cv2
import numpy as np

def adjust_saturation(image, factor):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * factor, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

def apply_warm_tone(image, blue_shift=0, green_shift=0, red_shift=0):
    b, g, r = cv2.split(image.astype(np.float32))
    b = np.clip(b + blue_shift, 0, 255)
    g = np.clip(g + green_shift, 0, 255)
    r = np.clip(r + red_shift, 0, 255)
    return cv2.merge([b, g, r]).astype(np.uint8)

def apply_fade(image, factor=0.1):
    faded = image.astype(np.float32)
    white_layer = np.ones_like(faded) * 255
    faded = cv2.addWeighted(faded, 1 - factor, white_layer, factor, 0)
    return np.clip(faded, 0, 255).astype(np.uint8)

def apply_era_palette(image, era):
    result = image.copy()

    if era == "1900s":
        result = adjust_saturation(result, 0.45)
        result = apply_warm_tone(result, blue_shift=-10, green_shift=0, red_shift=18)
        result = apply_fade(result, 0.18)

    elif era == "1930s":
        result = adjust_saturation(result, 0.60)
        result = apply_warm_tone(result, blue_shift=-5, green_shift=2, red_shift=10)
        result = apply_fade(result, 0.12)

    elif era == "1950s":
        result = adjust_saturation(result, 0.90)
        result = apply_warm_tone(result, blue_shift=0, green_shift=3, red_shift=8)
        result = apply_fade(result, 0.05)

    elif era == "1970s":
        result = adjust_saturation(result, 0.80)
        result = apply_warm_tone(result, blue_shift=-8, green_shift=6, red_shift=15)
        result = apply_fade(result, 0.10)

    return result