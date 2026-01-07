# app.py

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import cv2
import numpy as np
import mediapipe as mp
from feedback import squat_feedback, pushup_feedback

app = FastAPI()
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=True)

@app.post("/pose/")
async def analyze_pose(exercise: str, file: UploadFile = File(...)):
    """
    Receives an image and exercise type, returns feedback and angle.
    """
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)
    if not results.pose_landmarks:
        return JSONResponse({"feedback": "No person detected", "angle": None, "reps": None})
    if exercise.lower() == "squat":
        feedback, angle = squat_feedback(results.pose_landmarks)
    elif exercise.lower() == "pushup":
        feedback, angle = pushup_feedback(results.pose_landmarks)
    else:
        feedback, angle = "Unknown exercise", None
    return JSONResponse({"feedback": feedback, "angle": angle})