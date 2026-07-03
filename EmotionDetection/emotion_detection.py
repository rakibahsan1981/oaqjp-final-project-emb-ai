"""
emotion_detection.py

This module provides a single function, emotion_detector, which sends
text to the Watson NLP EmotionPredict service and returns the detected
emotion scores along with the dominant emotion.
"""

import json
import requests


def emotion_detector(text_to_analyse):
    """
    Send text_to_analyse to the Watson NLP EmotionPredict service and
    return a dictionary containing the scores for anger, disgust, fear,
    joy, and sadness, plus the dominant_emotion (the emotion with the
    highest score).

    If the input text is blank/invalid, the Watson service returns a
    400 status code. In that case every key in the returned dictionary
    is set to None so the caller can detect and handle the error.
    """
    url = ('https://sn-watson-emotion.labs.skills.network/v1/'
           'watson.runtime.nlp.v1/NlpService/EmotionPredict')
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyse}}

    response = requests.post(url, json=input_json, headers=headers)

    # Task 7: handle blank/invalid input -> Watson returns status 400
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    formatted_response = json.loads(response.text)
    emotions = formatted_response['emotionPredictions'][0]['emotion']

    anger = emotions['anger']
    disgust = emotions['disgust']
    fear = emotions['fear']
    joy = emotions['joy']
    sadness = emotions['sadness']

    emotion_scores = {
        'anger': anger,
        'disgust': disgust,
        'fear': fear,
        'joy': joy,
        'sadness': sadness
    }

    # The dominant emotion is whichever key has the highest score
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        'anger': anger,
        'disgust': disgust,
        'fear': fear,
        'joy': joy,
        'sadness': sadness,
        'dominant_emotion': dominant_emotion
    }
