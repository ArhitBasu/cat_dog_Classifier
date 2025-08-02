# Cat vs Dog Classifier (Cloud Deployed)

This project is a **binary image classifier** (Cat vs Dog) deployed to the **cloud using [Modal](https://modal.com)** and connected via a **Flask-based web interface**. It allows users to upload an image and receive a prediction in real time.

---

##  Features

- Cloud-hosted image classification using a pre-trained Keras model
- Fast and lightweight HTML UI using Flask
- Integrated with Modal’s latest SDK (v1.0+) for serverless deployment
- Works on any machine with Python & a browser

---

## How it Works

1. Upload an image (`.jpg`, `.png`) via the browser
2. Flask sends the image bytes to the Modal-deployed model
3. Modal executes the classification remotely
4. Prediction (Cat/Dog) is displayed on the web page

---

##  Tech Stack

-  Python 3.12
-  TensorFlow / Keras
-  Modal (Cloud Function Deployment)
-  Flask (Web server)
-  HTML (Frontend)

---


