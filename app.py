from flask import Flask, render_template, request
import cv2
import numpy as np
import os
from tensorflow.keras.models import load_model

app = Flask(__name__)

# Load trained models
age_model = load_model("models/age_model.h5")
gender_model = load_model("models/gender_model.h5")

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

IMG_SIZE = (224, 224)

# ---------- Image Preprocessing ----------
def preprocess_image(img_path):
    img = cv2.imread(img_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, IMG_SIZE)
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

# ---------- Age Range Logic ----------
def get_age_range(age):
    if age <= 10:
        return "0-10"
    elif age <= 20:
        return "11-20"
    elif age <= 30:
        return "21-30"
    elif age <= 40:
        return "31-40"
    elif age <= 50:
        return "41-50"
    elif age <= 60:
        return "51-60"
    else:
        return "60+"

# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def index():
    gender = age_range = image_path = None

    if request.method == "POST":
        file = request.files["image"]
        image_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(image_path)

        img = preprocess_image(image_path)

        # Predictions
        gender_prob = gender_model.predict(img)[0][0]
        age_pred = age_model.predict(img)[0][0]

        gender = "Male" if gender_prob < 0.5 else "Female"

        age_numeric = int(age_pred * 100)  # because age was normalized
        age_range = get_age_range(age_numeric)

    return render_template(
        "index.html",
        gender=gender,
        age=age_range,
        image=image_path
    )

if __name__ == "__main__":
    app.run(debug=True)
