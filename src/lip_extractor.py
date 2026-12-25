"""Mouth ROI, polygon segmentation mask and upper/lower contour overlays."""
import cv2
import numpy as np
from .geometry import MOUTH_OUTER, UPPER_LIP, LOWER_LIP, UPPER_LIP_REGION, LOWER_LIP_REGION, points_xy

def extract_mouth(frame, landmarks, padding=.35):
    h, w = frame.shape[:2]
    outer = points_xy(landmarks, MOUTH_OUTER, w, h)
    x0, y0 = outer.min(axis=0); x1, y1 = outer.max(axis=0)
    pad_x, pad_y = max(4, (x1-x0)*padding), max(4, (y1-y0)*padding)
    x0, y0 = max(0, int(x0-pad_x)), max(0, int(y0-pad_y))
    x1, y1 = min(w, int(x1+pad_x)+1), min(h, int(y1+pad_y)+1)
    if x1 <= x0 or y1 <= y0: return None, None, None
    crop = frame[y0:y1, x0:x1].copy()
    def masked_region(indices):
        mask = np.zeros(crop.shape[:2], dtype=np.uint8)
        contour = np.rint(points_xy(landmarks, indices, w, h) - [x0, y0]).astype(np.int32)
        cv2.fillPoly(mask, [contour], 255)
        return cv2.bitwise_and(crop, crop, mask=mask)
    mask = np.zeros(crop.shape[:2], dtype=np.uint8)
    local = np.rint(outer - [x0, y0]).astype(np.int32)
    cv2.fillPoly(mask, [local], 255)
    segmented = cv2.bitwise_and(crop, crop, mask=mask)
    upper = masked_region(UPPER_LIP_REGION)
    lower = masked_region(LOWER_LIP_REGION)
    return crop, segmented, upper, lower, (x0, y0, x1, y1)

def draw_lip_overlay(frame, landmarks):
    h, w = frame.shape[:2]
    outer = np.rint(points_xy(landmarks, MOUTH_OUTER, w, h)).astype(np.int32)
    upper = np.rint(points_xy(landmarks, UPPER_LIP, w, h)).astype(np.int32)
    lower = np.rint(points_xy(landmarks, LOWER_LIP, w, h)).astype(np.int32)
    cv2.polylines(frame, [outer], True, (60, 220, 255), 2, cv2.LINE_AA)
    cv2.polylines(frame, [upper], False, (50, 100, 255), 2, cv2.LINE_AA)
    cv2.polylines(frame, [lower], False, (255, 140, 50), 2, cv2.LINE_AA)
    return frame
