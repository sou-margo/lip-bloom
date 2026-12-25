# LipBloom

LipBloom is a local Streamlit application for explainable geometric analysis of mouth movement in video. It uses OpenCV for video I/O, YuNet deep-learning face detection, and 68-point LBF facial landmark localization. It measures mouth geometry frame by frame, creates an annotated MP4, shows time-series charts, and exports the measurement table as CSV.

LipBloom reports visual mouth activity only. It does not infer speech, words, or phonemes, and its activity labels are not a clinical or speaker-independent measure.

## Features

- Upload MP4, MOV, AVI, MKV, or M4V video.
- CPU-based YuNet deep-learning face detection and LBF 68-point landmarks. The largest detected face is selected as the primary face.
- Configurable processing width and frame sampling interval.
- Landmark-derived mouth ROI, separate upper/lower lip polygon masks, contour visualization, and boundary overlays.
- Pixel and face-width normalized mouth geometry, temporal velocities, movement amplitude, and clip-relative activity labels.
- Actual annotated video and CSV downloads, with per-frame missing values preserved when a face is not detected.
- Interactive charts and video metadata / processing performance summary.

## Installation

Python 3.11 is recommended, especially on Apple Silicon. Python 3.15 does not currently have a dependable compatible wheel set for this project's OpenCV stack. The project includes the [YuNet face detector ONNX model](models/face_detection_yunet_2023mar.onnx) from [OpenCV Zoo](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) and the pretrained [LBF landmark model](models/lbfmodel.yaml) from the [GSOC2017 LBF model repository](https://github.com/kurnianggoro/GSOC2017).

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On macOS, if `python3.11` is unavailable, install Python 3.11 with Homebrew and repeat the commands above. The app does not require CUDA or a separately downloaded model file.

## Run

```bash
streamlit run app.py
```

Open the local URL Streamlit prints. Upload a face-visible video, set the sampling and processing resolution, then choose **Start analysis**. The annotated video and CSV download buttons appear after successful processing. The app runs locally; uploaded content is written to a temporary directory during processing.

## Architecture

```mermaid
flowchart LR
  V[Uploaded video] --> VP[OpenCV acquisition and sampling]
  VP --> FD[YuNet deep-learning face detector]
  FD --> LBF[LBF 68-point landmark regressor]
  LBF --> ROI[Mouth ROI and polygon mask]
  LBF --> G[Geometric feature extraction]
  ROI --> A[Frame annotations]
  G --> T[Temporal analysis and labels]
  A --> MP4[Annotated MP4]
  T --> C[Streamlit charts and CSV]
```

| Module | Responsibility |
|---|---|
| `src/video_processor.py` | Video metadata, frame access, and resolution preprocessing |
| `src/face_detector.py` | YuNet deep face detection, LBF landmark localization, and primary-face selection |
| `src/geometry.py` | Landmark constants and mouth geometry calculations |
| `src/lip_extractor.py` | Landmark-based crop and polygon mask, plus contour overlay |
| `src/temporal_analyzer.py` | Time derivatives and explainable activity labels |
| `src/video_annotator.py` | Visible overlays and MP4 encoding |
| `src/pipeline.py` | End-to-end orchestration and progress callbacks |
| `ui/` and `app.py` | Streamlit layout, styling, charts, upload, and exports |

## Academic method references

- YuNet face detection: Wu, W., Peng, H., and Yu, S. “YuNet: A Tiny Millisecond-Level Face Detector.” *Machine Intelligence Research*, 20(5), 656–665, 2023. The supplied OpenCV Zoo model directory identifies its files as MIT licensed.
- LBF facial landmarks: Ren, S., Cao, X., Wei, Y., and Sun, J. “Face Alignment at 3000 FPS via Regressing Local Binary Features.” *CVPR*, 2014. LipBloom uses LBF for 68-point localization, not as a deep neural network.

## Processing and measurements

1. OpenCV reads video metadata and decodes frames.
2. The selected sampling interval skips frames before analysis. Frames wider than the configured limit are downscaled while preserving aspect ratio.
3. The YuNet ONNX neural detector finds faces on CPU; Facemark LBF localizes 68 facial landmarks inside the largest detected face. If no face or landmarks are detected, the row remains in the output with missing geometric values.
4. The mouth ROI is bounded from the outer-mouth landmark contour. Polygon masks isolate the outer mouth region and separate upper and lower lip strips using the corresponding inner and outer landmark contours. This is geometric landmark-based segmentation, not a learned pixel-level lip segmentation model.
5. Mouth geometry and temporal features are computed and shown in the interface and CSV.
6. The sampled annotated frames are encoded as MP4 at `input FPS / sampling interval`, preserving approximately the source duration.

Let (p_i=(x_i,y_i)) denote a landmark in image coordinates. Euclidean distance is (d(p_i,p_j)=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}).

- Mouth width (W=d(p_{61},p_{291})), the mouth corners.
- Mouth height (H) is the mean of distances (13,14), (82,87), and (312,317), measuring inner-mouth opening at three locations.
- Mouth opening ratio / MAR (= H/W). This ratio is dimensionless and reduces sensitivity to image scale.
- Normalized width and height are (W/F) and (H/F), where (F=d(p_{234},p_{454})) is a cheek-to-cheek face-width proxy.
- Mouth center is the midpoint of landmarks 61 and 291, reported in image coordinates normalized by frame width and height.
- Temporal velocity is the finite difference derivative of the feature with respect to timestamp, in feature units per second. Center speed is the Euclidean norm of normalized horizontal and vertical center velocities.
- Upper and lower lip positions are the mean normalized image y coordinates of their three central outer-contour landmarks. Movement smoothness is reported as (1/(1+|a|)), where (a) is the finite difference of center speed; it is a clip- and sampling-dependent descriptive index. Estimated movement frequency is the count rate between local maxima of the opening-ratio sequence and is omitted when fewer than two peaks are present.
- Movement amplitude is opening ratio minus the clip median. `open` is assigned above the clip's 65th percentile opening ratio with a minimum of 0.12; `closed` uses ratio below 0.045; values between are `partially open`. These are transparent heuristics, not validated speech labels.
- High/low activity uses the 70th percentile of normalized mouth-center speed within the clip.

YuNet is the deep-learning component for face detection. LBF is a trained local-binary-feature landmark regressor, and lip-region segmentation and measurements are geometric computer-vision operations. The 68-point LBF landmarks are image-based estimates. The face-width normalization uses the outer jaw points as a scale proxy and does not fully compensate for yaw, perspective, camera motion, occlusion, facial hair, or poor illumination. No optical flow is used: landmarks are refit on each sampled frame and their sequence provides the tracked geometry.

## Validation

Run component tests:

```bash
pytest -q
```

Tests verify geometric calculations, temporal feature derivation and activity labels, ROI masking, video metadata, and encoded annotation output on generated frames. For an end-to-end demonstration, use a real face-visible video and inspect detection rate and annotated output; no accuracy score is claimed because no labeled benchmark has been evaluated.

## Limitations and next steps

- Primary-face selection is largest-face-per-frame, not persistent identity association; crowded scenes may switch the selected person.
- YuNet face detection and LBF can lose landmarks with occlusion, profile pose, blur, or challenging lighting. The application has not been evaluated against a labeled pose/illumination benchmark, so robustness across these conditions is not quantified. Missing frames are recorded rather than filled with fabricated measurements.
- Lip contours follow LBF topology and do not distinguish vermilion border pixels with a dedicated segmentation network.
- Analysis runs synchronously in the Streamlit session. Very long videos may use substantial memory because sampled crops and annotated frames are retained for the interface. Use a larger sampling interval or lower processing width for long clips.
- Webcam capture, camera calibration, head-pose compensation, phoneme recognition, and speaker-independent evaluation are outside this implementation.
