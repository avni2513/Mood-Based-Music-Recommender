# ===============================
# MOOD BASED MUSIC RECOMMENDER
# ===============================

import webbrowser
import random
import cv2
import numpy as np
from deepface import DeepFace
import time

# ===============================
# EMOTION → RANDOM PLAYLISTS
# ===============================

playlist_links = {
"happy": [

    "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC",
    "https://open.spotify.com/playlist/37i9dQZF1DX9XIFQuFvzM4",
    "https://open.spotify.com/playlist/37i9dQZF1DX0UrRvztWcAU",
    "https://open.spotify.com/playlist/37i9dQZF1DWU4EQPjP9ZpS",
    "https://open.spotify.com/playlist/37i9dQZF1EVJSvZp5AOML2",
    "https://open.spotify.com/playlist/0jrlHA5UmxRxJjoykf7qRY",
    "https://open.spotify.com/playlist/37i9dQZF1EIeEZPgsd7pko",
    "https://open.spotify.com/playlist/3js3hpQgKTaVtxqSuU3sLg",
    "https://open.spotify.com/playlist/37i9dQZF1DX1H4LbvY4OJi",
    "https://open.spotify.com/playlist/37i9dQZF1DX2sUQwD7tbmL"

],

"sad": [

    "https://open.spotify.com/playlist/37i9dQZF1DX7qK8ma5wgG1",
    "https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634",
    "https://open.spotify.com/playlist/37i9dQZF1DWVrtsSlLKzro",
    "https://open.spotify.com/playlist/37i9dQZF1DXbrUpGvoi3TS",
    "https://open.spotify.com/playlist/37i9dQZF1DWZUAeYvs88zc",
    "https://open.spotify.com/playlist/37i9dQZF1DXaXDsfv6nvZ5",
    "https://open.spotify.com/playlist/37i9dQZF1DX59NCqCqJtoH",
    "https://open.spotify.com/playlist/37i9dQZF1DWX83CujKHHOn",
    "https://open.spotify.com/playlist/37i9dQZF1DX6xZZEgC9Ubl",
    "https://open.spotify.com/playlist/37i9dQZF1DWVV27DiNWxkR"

],

"angry": [

    "https://open.spotify.com/playlist/37i9dQZF1DX1tyCD9QhIWF",
    "https://open.spotify.com/playlist/37i9dQZF1DWY3PJWG3ogmJ",
    "https://open.spotify.com/playlist/37i9dQZF1DX8FwnYE6PRvL",
    "https://open.spotify.com/playlist/37i9dQZF1DX4eRPd9frC1m",
    "https://open.spotify.com/playlist/37i9dQZF1DWXIcbzpLauPS",
    "https://open.spotify.com/playlist/37i9dQZF1DWYxwmBaMqxsl",
    "https://open.spotify.com/playlist/37i9dQZF1DWZryfp6NSvtz",
    "https://open.spotify.com/playlist/37i9dQZF1DWVtgG63SDdt8",
    "https://open.spotify.com/playlist/37i9dQZF1DWU6wgbn6P7cb",
    "https://open.spotify.com/playlist/37i9dQZF1DX6hvx6DsW6LS"

],

"neutral": [

    "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6",
    "https://open.spotify.com/playlist/37i9dQZF1DWZeKCadgRdKQ",
    "https://open.spotify.com/playlist/37i9dQZF1DX889U0CL85jj",
    "https://open.spotify.com/playlist/37i9dQZF1DX4PP3DA4J0N8",
    "https://open.spotify.com/playlist/37i9dQZF1DWWEJlAGA9gs0",
    "https://open.spotify.com/playlist/37i9dQZF1DX0SM0LYsmbMT",
    "https://open.spotify.com/playlist/37i9dQZF1DWUFAJPVM3HTX",
    "https://open.spotify.com/playlist/37i9dQZF1DX2yvmlOdMYzV",
    "https://open.spotify.com/playlist/37i9dQZF1DWV7EzJMK2FUI",
    "https://open.spotify.com/playlist/37i9dQZF1DX9sIqqvKsjG8"

],

"surprise": [

    "https://open.spotify.com/playlist/37i9dQZF1DX0BcQWzuB7ZO",
    "https://open.spotify.com/playlist/37i9dQZF1DX4JAvHpjipBk",
    "https://open.spotify.com/playlist/37i9dQZF1DX1s9knjP51Oa",
    "https://open.spotify.com/playlist/37i9dQZF1DX2TRYkJECvfC",
    "https://open.spotify.com/playlist/37i9dQZF1DWYmmr74INQlb",
    "https://open.spotify.com/playlist/37i9dQZF1DX8CopunbDxgW",
    "https://open.spotify.com/playlist/37i9dQZF1DX5Vy6DFOcx00",
    "https://open.spotify.com/playlist/37i9dQZF1DX6ziVCJnEm59",
    "https://open.spotify.com/playlist/37i9dQZF1DX3Fzl4v1yeny",
    "https://open.spotify.com/playlist/37i9dQZF1DWXJfnUiYjUKT"

],

"fear": [

    "https://open.spotify.com/playlist/37i9dQZF1DWU0ScTcjJBdj",
    "https://open.spotify.com/playlist/37i9dQZF1DX6VdMW310YC7",
    "https://open.spotify.com/playlist/37i9dQZF1DWYcDQ1hSjOpY",
    "https://open.spotify.com/playlist/37i9dQZF1DWYBO1MoTDhZI",
    "https://open.spotify.com/playlist/37i9dQZF1DX8NTLI2TtZa6",
    "https://open.spotify.com/playlist/37i9dQZF1DWXLeA8Omikj7",
    "https://open.spotify.com/playlist/37i9dQZF1DX7gIoKXt0gmx",
    "https://open.spotify.com/playlist/37i9dQZF1DX4fpCWaHOned",
    "https://open.spotify.com/playlist/37i9dQZF1DWZd79rJ6a7lp",
    "https://open.spotify.com/playlist/37i9dQZF1DWU13kKnk03AP"

],

"disgust": [

    "https://open.spotify.com/playlist/37i9dQZF1DWUvHZA1zLcjW",
    "https://open.spotify.com/playlist/37i9dQZF1DXdbXrPNafg9d",
    "https://open.spotify.com/playlist/37i9dQZF1DX4E3UdUs7fUx",
    "https://open.spotify.com/playlist/37i9dQZF1DX5trt9i14X7j",
    "https://open.spotify.com/playlist/37i9dQZF1DWVFeEut75IAL",
    "https://open.spotify.com/playlist/37i9dQZF1DWZqd5JICZI0u",
    "https://open.spotify.com/playlist/37i9dQZF1DWVRSukIED0e9",
    "https://open.spotify.com/playlist/37i9dQZF1DX186v583rmzp",
    "https://open.spotify.com/playlist/37i9dQZF1DWYMF1dVg8eDM",
    "https://open.spotify.com/playlist/37i9dQZF1DX0XUsuxWHRQd"

],    
}

def open_playlist(stable_emotion):

    selected_playlist = random.choice(
        playlist_links.get(
            stable_emotion,
            playlist_links["neutral"]
        )
    )

    print(
        f"Opening playlist for emotion "
        f"'{stable_emotion}'"
    )

    webbrowser.open_new_tab(selected_playlist)

# ===============================
# WEBCAM + EMOTION DETECTION
# ===============================

faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

cap = cv2.VideoCapture(0)

cap.set(3, 600)
cap.set(4, 800)

display_mode = "color"

print(
    "Press 'c' for color, "
    "'g' for grayscale, "
    "'b' for both, "
    "'q' to quit."
)

prev_emotion = None
stable_emotion = None

emotion_start_time = time.time()

while True:

    success, img = cap.read()

    if not success:
        print("Camera not working")
        break

    img = cv2.flip(img, 1)

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    faces = faceCascade.detectMultiScale(
        gray,
        1.1,
        4
    )

    try:

        result = DeepFace.analyze(
            img,
            actions=['emotion'],
            enforce_detection=False
        )

        current_emotion = result[0]['dominant_emotion']

    except Exception as e:

        print(e)
        continue

    # ===============================
    # STABLE EMOTION CHECK
    # ===============================

    if current_emotion == prev_emotion:

        duration = time.time() - emotion_start_time

        if (
            duration >= 3 and
            current_emotion != stable_emotion
        ):

            stable_emotion = current_emotion

            print(
                f"Detected stable emotion: "
                f"{stable_emotion}"
            )

            open_playlist(stable_emotion)

            cap.release()
            cv2.destroyAllWindows()

            break

    else:

        prev_emotion = current_emotion
        emotion_start_time = time.time()

    emotion_to_display = (
        stable_emotion
        if stable_emotion
        else current_emotion
    )

    color_display = img.copy()

    gray_display = cv2.cvtColor(
        gray,
        cv2.COLOR_GRAY2BGR
    )

    for (x, y, w, h) in faces:

        for frame in [color_display, gray_display]:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            if emotion_to_display:

                cv2.putText(
                    frame,
                    emotion_to_display,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2,
                    cv2.LINE_4
                )

    combined_display = np.hstack(
        (color_display, gray_display)
    )

    if display_mode == "color":

        cv2.imshow(
            "Camera",
            color_display
        )

    elif display_mode == "grayscale":

        cv2.imshow(
            "Grayscale",
            gray_display
        )

    elif display_mode == "both":

        cv2.imshow(
            "Combined",
            combined_display
        )

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    elif key == ord('c'):

        display_mode = "color"
        print("Switched to Color Mode")

    elif key == ord('g'):

        display_mode = "grayscale"
        print("Switched to Grayscale Mode")

    elif key == ord('b'):

        display_mode = "both"
        print("Switched to Combined Mode")

cap.release()
cv2.destroyAllWindows()