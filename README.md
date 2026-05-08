# Mood Based Music Recommender

An AI-powered music recommendation system that detects user emotions in real-time using facial expression analysis and recommends mood-based Spotify playlists.

---

## Features

* Real-time emotion detection using DeepFace
* Webcam-based facial analysis
* Random Spotify playlist recommendation
* Multiple mood categories supported
* OpenCV visualization modes
* Streamlit-based user interface

---

## Supported Emotions

* Happy
* Sad
* Angry
* Neutral
* Surprise
* Fear
* Disgust

---

## Tech Stack

* Python
* DeepFace
* OpenCV
* NumPy
* Streamlit

---

## Run the Project

### 1. Activate Virtual Environment

```bash id="b0a9qc"
source .venv/bin/activate
```

### 2. Run Streamlit App

```bash id="u0g4y2"
python3 -m streamlit run app.py
```

### 3. Open Browser

Open:

```text id="w2l7mr"
http://localhost:8501
```

---

## Project Workflow

```text id="q7x4po"
Webcam → Emotion Detection → Mood Analysis →
Random Spotify Playlist → Browser Opens Playlist
```

---

## Notes

* Spotify Premium is not required
* Uses predefined public Spotify playlists
* Works locally using webcam input
* Playlist recommendations are randomized for every detected emotion
