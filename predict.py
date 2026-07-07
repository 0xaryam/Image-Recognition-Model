import tensorflow as tf
import numpy as np
from PIL import Image

# model
model = tf.keras.models.load_model("model/keras_model.h5")

# Read
with open("labels.txt", "r") as f:
    labels = [line.strip() for line in f.readlines()]

# image
image = Image.open("test.jpg").convert("RGB")
image = image.resize((224, 224))

image_array = np.array(image) / 255.0
image_array = np.expand_dims(image_array, axis=0)

prediction = model.predict(image_array)

index = np.argmax(prediction)
confidence = prediction[0][index]

print("Prediction:", labels[index])
print("Confidence:", confidence)