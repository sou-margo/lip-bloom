"""CPU deep face detection with YuNet plus 68-point LBF landmark localization."""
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
        detector_path = Path(__file__).resolve().parent.parent / "models" / "face_detection_yunet_2023mar.onnx"
        if not detector_path.is_file(): raise RuntimeError(f"YuNet face detector model is missing: {detector_path}")
        self.face_detector = cv2.FaceDetectorYN.create(
            str(detector_path), "", (320, 320), score_threshold=min_detection_confidence,
            nms_threshold=.3, top_k=5000)
        self.facemark = cv2.face.createFacemarkLBF()
        self.facemark.loadModel(str(model_path))
        self.min_detection_confidence = min_detection_confidence

    def detect(self, bgr, timestamp_ms=0):
        h, w = bgr.shape[:2]
        self.face_detector.setInputSize((w, h))
        _, faces = self.face_detector.detect(bgr)
        if faces is None or len(faces) == 0: return None
        primary = max(faces, key=lambda row: float(row[2]) * float(row[3]))[:4]
        primary = np.rint(primary).astype(np.int32)
        # FacemarkLBF's Python binding requires an int32 NumPy rectangle array.
        face_rect = np.asarray([primary], dtype=np.int32).reshape(-1, 4)
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        ok, shapes = self.facemark.fit(gray, face_rect)
        if not ok or not shapes: return None
        points = shapes[0].reshape(-1, 2)
        return [Landmark(float(x) / w, float(y) / h) for x, y in points]

    def close(self):
        self.facemark = None
