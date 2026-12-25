import cv2
import numpy as np
import pandas as pd
from src.geometry import mouth_geometry
from src.lip_extractor import extract_mouth
from src.temporal_analyzer import add_temporal_features
from src.video_annotator import write_video
from src.pipeline import process_video
from src.face_detector import FaceLandmarkDetector

class Point:
    def __init__(self, x, y): self.x, self.y = x, y

def fake_landmarks():
    # Standard 68-point layout, with a simple mouth and face width.
    p = [Point(.5,.5) for _ in range(68)]
    p[0], p[16] = Point(.3,.5), Point(.7,.5)
    for i,xy in zip(range(48,60),[(.4,.6),(.43,.58),(.46,.57),(.48,.58),(.50,.59),(.52,.58),(.54,.57),(.57,.58),(.6,.6),(.57,.62),(.54,.63),(.46,.63)]): p[i]=Point(*xy)
    p[54] = Point(.6,.6)
    p[60],p[61],p[62],p[63],p[64],p[65],p[66],p[67] = Point(.4,.6),Point(.45,.59),Point(.5,.59),Point(.55,.59),Point(.6,.6),Point(.55,.61),Point(.5,.61),Point(.45,.61)
    return p

def test_geometry_is_normalized():
    g = mouth_geometry(fake_landmarks(), 1000, 1000)
    assert round(g["mouth_width_px"]) == 200
    assert round(g["mouth_opening_ratio"], 3) == .1
    assert round(g["mouth_width_face_ratio"], 3) == .5

def test_roi_mask_and_crop():
    frame = np.full((1000,1000,3), 180, np.uint8)
    crop, seg, upper, lower, bounds = extract_mouth(frame, fake_landmarks())
    assert crop is not None and crop.shape[0] < 200 and crop.shape[1] < 400
    assert seg.shape == crop.shape and upper.shape == crop.shape and lower.shape == crop.shape and bounds[2] > bounds[0]
    assert np.any(np.all(seg == 180, axis=2)) and np.any(np.all(seg == 0, axis=2))
    assert np.count_nonzero(upper) > 0 and np.count_nonzero(lower) > 0
    assert np.count_nonzero(upper) < np.count_nonzero(seg)

def test_temporal_features_keep_missing_values():
    df = pd.DataFrame({"time_seconds":[0.,1.,2.],"mouth_opening_ratio":[.02,.2,np.nan],
      "mouth_width_face_ratio":[.3,.31,np.nan],"mouth_center_x_norm":[.5,.6,np.nan],"mouth_center_y_norm":[.5,.5,np.nan]})
    out = add_temporal_features(df)
    assert out.loc[0,"mouth_state"] == "closed"
    assert out.loc[1,"mouth_state"] == "open"
    assert out.loc[2,"mouth_state"] == "undetected"
    assert np.isnan(out.loc[2,"opening_velocity_per_s"])

def test_annotated_video_writer(tmp_path):
    path = tmp_path / "out.mp4"
    frame = np.zeros((64,64,3), np.uint8)
    write_video([frame,frame], path, 10, (64,64))
    cap = cv2.VideoCapture(str(path))
    assert cap.isOpened() and int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) == 2
    cap.release()

def test_pipeline_processes_video_with_no_face(tmp_path):
    source, output = tmp_path / "blank.mp4", tmp_path / "annotated.mp4"
    writer = cv2.VideoWriter(str(source), cv2.VideoWriter_fourcc(*"mp4v"), 10, (160,120))
    for _ in range(4): writer.write(np.zeros((120,160,3), np.uint8))
    writer.release()
    result = process_video(source, output, sample_every=2, max_width=160)
    assert result["metadata"]["processed_frames"] == 2
    assert result["summary"]["detection_rate"] == 0
    assert output.is_file() and output.stat().st_size > 0

def test_lbf_fit_accepts_numpy_face_rectangles():
    class FakeDetector:
        def setInputSize(self, _size): pass
        def detect(self, _frame):
            return 1, np.asarray([[15, 15, 80, 80, 0,0,0,0,0,0,0,0,0,0,.9]], dtype=np.float32)
    detector = FaceLandmarkDetector()
    detector.face_detector = FakeDetector()
    try:
        points = detector.detect(np.zeros((120,120,3), dtype=np.uint8))
        assert points is not None and len(points) == 68
    finally:
        detector.close()
