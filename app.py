import streamlit as st
import subprocess

st.set_page_config(
    page_title="Mood Based Music Recommender",
    page_icon="🎵",
    layout="centered"
)

st.title("🎵 Mood Based Music Recommender")

st.write(
    "Detect your emotion using webcam "
    "and open a matching Spotify playlist."
)

if st.button("Start Detection"):

    st.success("Starting webcam...")

    subprocess.run(["python3", "main.py"])