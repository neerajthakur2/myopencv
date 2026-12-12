import cv2
import streamlit as st

st.title("Live Face & Eye Detection")

# Toggle webcam on/off
run = st.checkbox("Start Camera")
frame_placeholder = st.empty()

# Load Haar cascades (cached so they don't reload on every rerun)
@st.cache_resource
def load_cascades():
    face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    eye = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
    return face, eye

face_cascade, eye_cascade = load_cascades()

if run:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    while run:
        ret, frame = cap.read()
        if not ret or frame is None:
            st.error("Failed to access webcam.")
            break

        # Mirror the frame horizontally
        frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            roi_gray = gray[y:y + h, x:x + w]
            roi_color = frame[y:y + h, x:x + w]

            eyes = eye_cascade.detectMultiScale(roi_gray)
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)

        # Convert BGR (OpenCV) to RGB (Streamlit) before displaying
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame_rgb, channels="RGB")

    cap.release()
