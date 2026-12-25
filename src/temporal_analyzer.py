"""Explainable temporal features and activity labels."""
import numpy as np
import pandas as pd

def add_temporal_features(df):
    df = df.copy().sort_values("time_seconds").reset_index(drop=True)
    t = df.time_seconds.to_numpy(float)
    for col, out in [("mouth_opening_ratio", "opening_velocity_per_s"),
                     ("mouth_width_face_ratio", "width_velocity_per_s"),
                     ("mouth_center_x_norm", "center_x_velocity_per_s"),
                     ("mouth_center_y_norm", "center_y_velocity_per_s")]:
        y = df[col].to_numpy(float)
        v = np.full(len(y), np.nan)
        valid = np.isfinite(y)
        if valid.sum() > 1:
            v[valid] = np.gradient(y[valid], t[valid]) if len(np.unique(t[valid])) > 1 else np.nan
        df[out] = v
    speed = np.hypot(df.center_x_velocity_per_s, df.center_y_velocity_per_s)
    df["mouth_center_speed_norm_per_s"] = speed
    center_accel = np.full(len(df), np.nan)
    valid_speed = speed.notna().to_numpy()
    if valid_speed.sum() > 1 and len(np.unique(t[valid_speed])) > 1:
        center_accel[valid_speed] = np.gradient(speed.to_numpy()[valid_speed], t[valid_speed])
    df["center_acceleration_norm_per_s2"] = center_accel
    df["movement_smoothness"] = 1 / (1 + np.abs(center_accel))
    baseline = df.mouth_opening_ratio.median() if df.mouth_opening_ratio.notna().any() else np.nan
    df["movement_amplitude"] = df.mouth_opening_ratio - baseline
    # Threshold is data-adaptive within this clip; fallback is a conservative geometric cutoff.
    threshold = max(.12, float(df.mouth_opening_ratio.quantile(.65)) if df.mouth_opening_ratio.notna().any() else .12)
    df["mouth_state"] = np.where(df.mouth_opening_ratio.isna(), "undetected", np.where(df.mouth_opening_ratio < .045, "closed", np.where(df.mouth_opening_ratio >= threshold, "open", "partially open")))
    activity_cut = float(speed.quantile(.70)) if speed.notna().any() else np.inf
    df["activity_level"] = np.where(speed.isna(), "undetected", np.where(speed >= activity_cut, "high activity", "low activity"))
    return df

def summarize(df):
    valid = df[df.mouth_opening_ratio.notna()]
    detected = len(valid)
    openings = valid[["time_seconds", "mouth_opening_ratio"]].dropna().to_numpy()
    peaks = []
    for i in range(1, len(openings)-1):
        if openings[i,1] > openings[i-1,1] and openings[i,1] >= openings[i+1,1]: peaks.append(openings[i,0])
    frequency = (len(peaks)-1) / (peaks[-1]-peaks[0]) if len(peaks) > 1 and peaks[-1] > peaks[0] else None
    return {"sampled_frames": int(len(df)), "detected_frames": int(detected),
            "detection_rate": detected / len(df) if len(df) else 0.0,
            "mean_opening_ratio": float(valid.mouth_opening_ratio.mean()) if detected else None,
            "max_opening_ratio": float(valid.mouth_opening_ratio.max()) if detected else None,
            "high_activity_samples": int((df.activity_level == "high activity").sum()),
            "estimated_movement_frequency_hz": float(frequency) if frequency is not None else None,
            "mean_movement_smoothness": float(df.movement_smoothness.mean()) if df.movement_smoothness.notna().any() else None}
