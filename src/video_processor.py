"""Video acquisition, sampling, preprocessing and metadata."""
from dataclasses import dataclass
import cv2

@dataclass
class VideoInfo:
    fps: float
    frame_count: int
    width: int
    height: int
    duration_seconds: float

def inspect_video(path):
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise ValueError("OpenCV could not open this video. Try MP4, MOV, or AVI encoded with a supported codec.")
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
    count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    cap.release()
    if width <= 0 or height <= 0 or count <= 0:
        raise ValueError("The video has no readable frames or valid dimensions.")
    if fps <= 0: fps = 25.0
    return VideoInfo(fps, count, width, height, count / fps)

def resize_frame(frame, max_width):
    h, w = frame.shape[:2]
    if max_width and w > max_width:
        scale = max_width / w
        return cv2.resize(frame, (max_width, max(1, int(h * scale))), interpolation=cv2.INTER_AREA)
    return frame
