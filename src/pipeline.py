"""End-to-end video processing orchestration."""
import time
import cv2
import pandas as pd
from .video_processor import inspect_video, resize_frame
from .face_detector import FaceLandmarkDetector
from .geometry import mouth_geometry
from .lip_extractor import extract_mouth
from .temporal_analyzer import add_temporal_features, summarize
from .video_annotator import annotate_frame, write_video

def process_video(input_path, output_path, sample_every=1, max_width=960, progress=None):
    info = inspect_video(input_path)
    cap = cv2.VideoCapture(str(input_path))
    detector = FaceLandmarkDetector()
    rows, annotated, crops, segmented_crops, upper_lips, lower_lips = [], [], [], [], [], []
    started = time.perf_counter(); frame_idx = 0; processed = 0
    try:
        while True:
            ok, raw = cap.read()
            if not ok: break
            if frame_idx % sample_every == 0:
                frame = resize_frame(raw, max_width)
                timestamp = frame_idx / info.fps
                landmarks = detector.detect(frame, int(timestamp * 1000))
                row = {"frame": frame_idx, "time_seconds": timestamp, "detected": landmarks is not None}
                if landmarks is not None:
                    row.update(mouth_geometry(landmarks, frame.shape[1], frame.shape[0]))
                    crop, segmented, upper_lip, lower_lip, _ = extract_mouth(frame, landmarks)
                    crops.append(crop); segmented_crops.append(segmented)
                    upper_lips.append(upper_lip); lower_lips.append(lower_lip)
                else:
                    row.update({k: float("nan") for k in ["mouth_width_px", "mouth_height_px", "mouth_opening_ratio", "mouth_width_face_ratio", "mouth_height_face_ratio", "mouth_center_x_norm", "mouth_center_y_norm", "upper_lip_y_norm", "lower_lip_y_norm", "face_width_px"]})
                    crops.append(None); segmented_crops.append(None); upper_lips.append(None); lower_lips.append(None)
                rows.append(row)
                annotated.append(annotate_frame(frame, landmarks, frame_idx, timestamp))
                processed += 1
                if progress: progress(min(1.0, frame_idx / max(info.frame_count, 1)))
            frame_idx += 1
    finally:
        cap.release(); detector.close()
    if not rows: raise ValueError("No video frames were processed.")
    df = add_temporal_features(pd.DataFrame(rows))
    h, w = annotated[0].shape[:2]
    # Sampling lowers output frame rate by the same factor, preserving clip duration.
    write_video(annotated, output_path, info.fps / sample_every, (w, h))
    elapsed = time.perf_counter() - started
    metadata = {"fps": info.fps, "duration_seconds": info.duration_seconds, "frame_count": info.frame_count,
                "width": info.width, "height": info.height, "processed_frames": len(rows),
                "sample_every": sample_every, "processing_seconds": elapsed,
                "processed_fps": len(rows) / elapsed if elapsed else None}
    return {"features": df, "summary": summarize(df), "metadata": metadata,
            "annotated_path": str(output_path), "mouth_crops": crops, "segmented_crops": segmented_crops,
            "upper_lip_crops": upper_lips, "lower_lip_crops": lower_lips,
            "sampled_frames": annotated}
