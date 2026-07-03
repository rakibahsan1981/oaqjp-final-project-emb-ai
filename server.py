"""
server.py

Flask web application that serves the Emotion Detection UI and exposes
an /emotionDetector endpoint. The endpoint accepts a piece of text,
runs it through the emotion_detector function from the EmotionDetection
package, and returns a human-readable summary of the detected emotions.

Blank or invalid input is handled gracefully and reported back to the
caller with a clear error message instead of a stack trace.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Read 'textToAnalyze' from the query string, run emotion detection,
    and return a formatted summary string. If the input was blank/
    invalid (dominant_emotion is None), return an error message asking
    the user to try again.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the application's main HTML page."""
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
