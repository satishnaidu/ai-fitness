# feedback.py

import numpy as np

def get_angle(a, b, c):
    """
    Calculates the angle at point 'b' given three landmark points.
    """
    a = np.array([a.x, a.y])
    b = np.array([b.x, b.y])
    c = np.array([c.x, c.y])
    ba = a - b
    bc = c - b
    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    angle = np.arccos(cosine_angle)
    return np.degrees(angle)

def squat_feedback(landmarks):
    """
    Checks the knee angle to give squat feedback.
    """
    left_hip = landmarks.landmark[23]
    left_knee = landmarks.landmark[25]
    left_ankle = landmarks.landmark[27]
    angle = get_angle(left_hip, left_knee, left_ankle)
    if angle < 70:
        return "Go Higher!", angle
    elif angle > 160:
        return "Go Lower!", angle
    else:
        return "Good Squat!", angle

def pushup_feedback(landmarks):
    """
    Checks the elbow angle to give pushup feedback.
    """
    left_shoulder = landmarks.landmark[11]
    left_elbow = landmarks.landmark[13]
    left_wrist = landmarks.landmark[15]
    angle = get_angle(left_shoulder, left_elbow, left_wrist)
    if angle < 60:
        return "Push Up!", angle
    elif angle > 160:
        return "Go Down!", angle
    else:
        return "Good Pushup!", angle