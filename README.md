🧠 Age & Gender Prediction Web App (Deep Learning)

A deep learning–based Age and Gender Prediction system built using TensorFlow, Keras, and Flask.
The application allows users to upload a face image and predicts:

👤 Gender (Male / Female)

🎂 Age Range (e.g., 0–10, 21–30, 51–60)

The project uses pre-trained deep learning models and focuses only on inference and deployment, making it lightweight and production-ready.

🚀 Demo Flow

Upload a face image

Model processes the image

Gender and age range are displayed on the web page

📁 Project Structure
age_gender_prediction/
│
├── models/
│   ├── age_model.h5
│   └── gender_model.h5
│
├── static/
│   └── uploads/
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
└── README.md

🧠 Models Used

Gender Model: Binary classification (Male / Female)

Age Model: Regression model (normalized age → mapped to age ranges)

🎯 Age Ranges
0–10
11–20
21–30
31–40
41–50
51–60
60+


No retraining is required. The app uses already trained .h5 models.

🛠️ Tech Stack

Python

TensorFlow / Keras

OpenCV

Flask

HTML & CSS

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/age-gender-prediction.git
cd age-gender-prediction

2️⃣ Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Add model files

Place your trained models inside the models/ folder:

models/
├── age_model.h5
└── gender_model.h5

▶️ Run the Application
python app.py


Open your browser and go to:

http://127.0.0.1:5000/

📸 Input Requirements

Clear face image

JPG / PNG format

Single face recommended for best accuracy

✅ Features

Upload image via browser

Real-time age & gender prediction

Clean and simple UI

Production-ready inference pipeline

Easy to deploy

📌 Future Improvements

🎥 Real-time webcam prediction

📊 Confidence score display

🎨 Modern UI (Bootstrap / Tailwind)

☁️ Cloud deployment (Render / AWS / Hugging Face)

📱 Mobile-friendly frontend