# main.py

import streamlit as st
import cv2
import mediapipe as mp
from feedback import squat_feedback, pushup_feedback
from stats import RepCounter

st.title("AI Fitness Coach")

exercise = st.selectbox("Choose exercise", ["Squat", "Pushup"])
run = st.button("Start Workout", key="start_button")

if run:
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose()
    cap = cv2.VideoCapture(0)
    counter = RepCounter(down_angle=70, up_angle=160) if exercise == "Squat" else RepCounter(down_angle=60, up_angle=160)
    stframe = st.empty()
    stop = st.button("Stop", key="stop_button")  # Create Stop button outside the loop
    while cap.isOpened():
        if stop:  # Check if Stop button is clicked
            break
        ret, frame = cap.read()
        if not ret:
            break
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        feedback, angle = "", 0
        if results.pose_landmarks:
            if exercise == "Squat":
                feedback, angle = squat_feedback(results.pose_landmarks)
            else:
                feedback, angle = pushup_feedback(results.pose_landmarks)
            reps = counter.update(angle)
            cv2.putText(image, f'Reps: {reps}', (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)
        cv2.putText(image, feedback, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
        stframe.image(image, channels="BGR")
    cap.release()
    cv2.destroyAllWindows()