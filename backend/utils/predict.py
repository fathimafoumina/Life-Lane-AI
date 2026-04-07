import os
import numpy as np
import joblib
from keras.models import load_model
from keras.utils import load_img, img_to_array

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
MODEL_DIR = os.path.join(PROJECT_ROOT, "models")

# Load fixed H5 models
drowsy_model = load_model(
    os.path.join(MODEL_DIR, "drowsiness_model_fixed.h5"),
    compile=False
)

pothole_model = load_model(
    os.path.join(MODEL_DIR, "pothole_model_fixed.h5"),
    compile=False
)

# Load sklearn lighting model
light_model = joblib.load(
    os.path.join(MODEL_DIR, "lighting_model.pkl")
)


def preprocess_image(img_path, target_size=(128, 128)):
    img = load_img(img_path, target_size=target_size)
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


def predict_drowsiness(img_path):
    img_array = preprocess_image(img_path)
    result = drowsy_model.predict(img_array, verbose=0)
    return "drowsy" if result[0][0] > 0.5 else "normal"


def predict_pothole(img_path):
    img_array = preprocess_image(img_path)
    result = pothole_model.predict(img_array, verbose=0)
    pred_class = int(np.argmax(result))
    return "pothole" if pred_class == 0 else "normal"


def predict_lighting(input_data):
    input_array = np.array(input_data, dtype=float).reshape(1, -1)
    result = light_model.predict(input_array)
    return "poor_light" if int(result[0]) == 1 else "good_light"