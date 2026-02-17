import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.efficientnet import preprocess_input
import json

MODEL_PATH = "best_model.h5"
LABELS_PATH = "labels.json"
IMG_SIZE = (224, 224)

# load model + labels
model = tf.keras.models.load_model(MODEL_PATH, compile=False)
with open(LABELS_PATH, "r") as f:
    LABELS = json.load(f)

img_path = "test_leaf.jpg"   # change as needed

img = image.load_img(img_path, target_size=IMG_SIZE)
x = image.img_to_array(img)
x = np.expand_dims(x, axis=0)

# IMPORTANT: same preprocessing as training
x = preprocess_input(x)

pred = model.predict(x)[0]
idx = int(np.argmax(pred))
conf = float(pred[idx]) * 100.0
label = LABELS[idx]

UNKNOWN_THRESH = 20.0  # <- use higher threshold

if conf < UNKNOWN_THRESH:
    print("Model is not confident enough. This leaf may be outside the trained classes.")
else:
    print(f"Predicted: {label}  (confidence: {conf:.1f}%)")
