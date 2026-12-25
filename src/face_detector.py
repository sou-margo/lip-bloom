"""CPU frontal-face detection and 68-point landmark localization with OpenCV LBF."""
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import cv2

@dataclass(frozen=True)
class Landmark:
    x: float
    y: float

class FaceLandmarkDetector:
    def __init__(self, min_detection_confidence=.5):
        if not hasattr(cv2, "face") or not hasattr(cv2.face, "createFacemarkLBF"):
            raise RuntimeError("OpenCV contrib FacemarkLBF is unavailable. Reinstall the pinned requirements.")
        model_path = Path(__file__).resolve().parent.parent / "models" / "lbfmodel.yaml"
        if not model_path.is_file(): raise RuntimeError(f"LBF landmark model is missing: {model_path}")
        cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
        self.cascade = cv2.CascadeClassifier(str(cascade_path))
        if self.cascade.empty(): raise RuntimeError("OpenCV's frontal face cascade could not be loaded.")
        self.facemark = cv2.face.createFacemarkLBF()
        self.facemark.loadModel(str(model_path))
        self.min_detection_confidence = min_detection_confidence

    def detect(self, bgr, timestamp_ms=0):
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        # Haar's scale changes provide a CPU-friendly face detector; LBF fits 68 landmarks.
        faces = self.cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5,
                                               minSize=(60, 60), flags=cv2.CASCADE_SCALE_IMAGE)
        if len(faces) == 0: return None
        primary = max(faces, key=lambda box: int(box[2]) * int(box[3]))
        # FacemarkLBF's Python binding requires an int32 NumPy rectangle array.
        face_rect = np.asarray([primary], dtype=np.int32).reshape(-1, 4)
        ok, shapes = self.facemark.fit(gray, face_rect)
        if not ok or not shapes: return None
        points = shapes[0].reshape(-1, 2)
        h, w = bgr.shape[:2]
        return [Landmark(float(x) / w, float(y) / h) for x, y in points]

    def close(self):
        self.facemark = None
