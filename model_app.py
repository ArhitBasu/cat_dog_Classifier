# model_app.py
import modal
import tensorflow as tf
import numpy as np
from PIL import Image
import io

app = modal.App("catdog-classifier")

image = (
    modal.Image.debian_slim()
    .pip_install("tensorflow", "numpy", "Pillow")
    .add_local_file("model.keras", remote_path="/model.keras")
)

@app.function()
def hello():
    print("app")

@app.function(image=image)
def classify(image_bytes: bytes) -> str:
    model = tf.keras.models.load_model("/model.keras")

    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((150,150))
    arr = np.array(img) / 255.0
    arr = np.expand_dims(arr, axis=0)

    pred = model.predict(arr)[0][0]
    return "Dog" if pred < 0.5 else "Cat"
