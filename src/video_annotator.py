"""Actual-frame annotation and encoded video output."""
import cv2
import numpy as np
from .geometry import mouth_geometry
from .lip_extractor import draw_lip_overlay

def annotate_frame(frame, landmarks, frame_number, time_seconds):
    out = frame.copy()
    if landmarks is None:
        cv2.putText(out, "Face not detected", (18, 34), cv2.FONT_HERSHEY_SIMPLEX, .7, (70, 170, 255), 2, cv2.LINE_AA)
        return out
    h, w = out.shape[:2]
    xs = [p.x*w for p in landmarks]; ys = [p.y*h for p in landmarks]
    cv2.rectangle(out, (int(min(xs)), int(min(ys))), (int(max(xs)), int(max(ys))), (70, 220, 130), 2)
    # Sparse facial landmarks keep the overlay legible.
    for p in landmarks[::12]: cv2.circle(out, (int(p.x*w), int(p.y*h)), 1, (220, 240, 220), -1)
    draw_lip_overlay(out, landmarks)
    g = mouth_geometry(landmarks, w, h)
    cv2.putText(out, f"MAR {g['mouth_opening_ratio']:.3f} | t={time_seconds:.2f}s", (18, 32), cv2.FONT_HERSHEY_SIMPLEX, .65, (245, 245, 245), 2, cv2.LINE_AA)
    cv2.putText(out, "Mouth contour / upper lip / lower lip", (18, h-18), cv2.FONT_HERSHEY_SIMPLEX, .48, (245,245,245), 1, cv2.LINE_AA)
    return out

def write_video(frames, path, fps, size):
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), max(float(fps), 1), size)
    if not writer.isOpened(): raise RuntimeError("Could not create annotated MP4 with the available OpenCV codec.")
    try:
        for frame in frames: writer.write(frame)
    finally: writer.release()
