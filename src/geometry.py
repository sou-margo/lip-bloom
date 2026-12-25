"""Mouth geometry helpers based on OpenCV LBF / iBUG 68-point landmarks."""
from __future__ import annotations

import math
import numpy as np

# OpenCV LBF / iBUG 68-point facial landmark topology. Ordered for mask construction.
MOUTH_OUTER = list(range(48, 60))
UPPER_LIP = list(range(48, 55))
LOWER_LIP = [48, 59, 58, 57, 56, 55, 54]
UPPER_LIP_REGION = [48, 49, 50, 51, 52, 53, 54, 64, 63, 62, 61, 60]
LOWER_LIP_REGION = [60, 67, 66, 65, 64, 54, 55, 56, 57, 58, 59, 48]
MOUTH_HEIGHT_PAIRS = [(62, 66), (61, 67), (63, 65)]
MOUTH_WIDTH_PAIR = (48, 54)

def points_xy(landmarks, indices, width, height):
    return np.asarray([(landmarks[i].x * width, landmarks[i].y * height) for i in indices], dtype=np.float32)

def distance(a, b):
    return float(math.hypot(float(a[0])-float(b[0]), float(a[1])-float(b[1])))

def mouth_geometry(landmarks, width, height):
    px = [(p.x * width, p.y * height) for p in landmarks]
    mouth_w = distance(px[48], px[54])
    # Mean of three inner-mouth vertical spans is less sensitive to one noisy pair.
    mouth_h = float(np.mean([distance(px[a], px[b]) for a, b in MOUTH_HEIGHT_PAIRS]))
    face_w = distance(px[0], px[16])
    center = ((px[48][0] + px[54][0]) / 2, (px[48][1] + px[54][1]) / 2)
    return {
        "mouth_width_px": mouth_w,
        "mouth_height_px": mouth_h,
        "mouth_opening_ratio": mouth_h / mouth_w if mouth_w else np.nan,
        "mouth_width_face_ratio": mouth_w / face_w if face_w else np.nan,
        "mouth_height_face_ratio": mouth_h / face_w if face_w else np.nan,
        "mouth_center_x_norm": center[0] / width,
        "mouth_center_y_norm": center[1] / height,
        "upper_lip_y_norm": float(np.mean([px[i][1] for i in (51, 52, 53)]) / height),
        "lower_lip_y_norm": float(np.mean([px[i][1] for i in (57, 58, 59)]) / height),
        "face_width_px": face_w,
    }
