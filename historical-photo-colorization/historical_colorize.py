import cv2
import numpy as np
import os
from period_utils import apply_period_palette

PROTO_PATH = "models/colorization_deploy_v2.prototxt"
MODEL_PATH = "models/colorization_release_v2.caffemodel"
POINTS_PATH = "models/pts_in_hull.npy"

def load_model():
    net = cv2.dnn.readNetFromCaffe(PROTO_PATH, MODEL_PATH)
    pts = np.load(POINTS_PATH)
    pts = pts.transpose().reshape(2, 313, 1, 1)

    class8 = net.getLayerId("class8_ab")
    conv8 = net.getLayerId("conv8_313_rh")

    net.getLayer(class8).blobs = [pts.astype(np.float32)]
    net.getLayer(conv8).blobs = [np.full([1, 313], 2.606, dtype="float32")]
    return net

net = load_model()

def colorize_image(image_path, period="1920s"):
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Could not load image.")

    scaled = image.astype("float32") / 255.0
    lab = cv2.cvtColor(scaled, cv2.COLOR_BGR2LAB)

    L = lab[:, :, 0]
    L_resized = cv2.resize(L, (224, 224))
    L_resized -= 50

    net.setInput(cv2.dnn.blobFromImage(L_resized))
    ab = net.forward()[0, :, :, :].transpose((1, 2, 0))
    ab = cv2.resize(ab, (image.shape[1], image.shape[0]))

    L_original = lab[:, :, 0]
    colorized = np.concatenate((L_original[:, :, np.newaxis], ab), axis=2)
    colorized = cv2.cvtColor(colorized, cv2.COLOR_LAB2BGR)
    colorized = np.clip(colorized, 0, 1)

    output = (255 * colorized).astype("uint8")
    refined = apply_period_palette(output, period)
    return image, refined

if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)

    image_path = "input/test.jpg"
    period = "ww2"

    original, result = colorize_image(image_path, period)
    cv2.imwrite(f"output/{period}_result.jpg", result)
    print("Saved output successfully.")