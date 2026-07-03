# Emotion Detection for Customer Feedback

## Project Overview
This project is an AI-based Emotion Detection application built for an
e-commerce company to analyze customer feedback on their signature
products. Unlike simple sentiment analysis (positive/negative), this
application extracts finer-grained emotions — **anger, disgust, fear,
joy, and sadness** — from customer text, and reports the **dominant
emotion** expressed.

The application is built using the **Watson NLP embeddable AI library**
for emotion prediction, packaged as a reusable Python module
(`EmotionDetection`), covered with unit tests, and deployed as a web
application using **Flask**.

## Features
- Detects and scores five emotions (anger, disgust, fear, joy, sadness)
  from any input text.
- Identifies the dominant emotion in the text.
- Exposes a simple web UI and a REST-style endpoint (`/emotionDetector`).
- Gracefully handles blank/invalid input with a clear error message.
- Fully unit tested.
- Passes static code analysis (PyLint) with a perfect score.

## Project Structure
```
Final_Project_Emotion_detection/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── static/
│   └── mywebscript.js
├── test_emotion_detection.py
├── server.py
├── requirements.txt
└── README.md
```

## Setup
```bash
pip install -r requirements.txt
```

## Running the Web Application
```bash
python3 server.py
```
Then open the app in your browser (in Skills Network Labs, use the
"Launch Application" button on port 5000).

## Running the Unit Tests
```bash
python3 -m unittest test_emotion_detection.py
```

## Running Static Code Analysis
```bash
pylint server.py
```

## Author
Created as the capstone project for the IBM "Building AI Powered
Chatbots Without Programming" / Python application development course.
