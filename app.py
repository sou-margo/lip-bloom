from pathlib import Path
import tempfile

import streamlit as st

from src.pipeline import process_video
from ui.components import chart, context_line, empty_state, format_metric, hero, metric_board, section, with_unit
from ui.styles import CSS

st.set_page_config(page_title="LipBloom · Video analysis", page_icon="◉", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(hero(), unsafe_allow_html=True)

st.markdown(
    section(
        "01",
        "Intake",
        "Video and analysis settings",
        "The clip stays on this machine. Sampling changes speed, not the measurements themselves.",
    ),
    unsafe_allow_html=True,
)

source_col, settings_col = st.columns([1.22, 0.78], gap="medium")
with source_col:
    with st.container(border=True):
        st.markdown('<p class="lb-panel-label"><span>01.1</span> Video source</p>', unsafe_allow_html=True)
        upload = st.file_uploader(
            "Choose a face-visible video",
            type=["mp4", "mov", "avi", "mkv", "m4v"],
            help="MP4, MOV, AVI, MKV, or M4V. The file is copied to a temporary directory only while analysis runs.",
        )
        if upload is not None:
            st.caption(f"{upload.name} · {upload.size / (1024 * 1024):.2f} MB")
            st.video(upload)

with settings_col:
    with st.container(border=True):
        st.markdown('<p class="lb-panel-label"><span>01.2</span> Sampling</p>', unsafe_allow_html=True)
        sample_every = st.select_slider(
            "Analyze every Nth frame",
            options=[1, 2, 3, 5],
            value=1,
            help="Output playback duration is preserved; larger values process faster.",
        )
        max_width = st.select_slider(
            "Processing width",
            options=[480, 640, 960, 1280],
            value=960,
            help="Frames wider than this are downscaled. Aspect ratio is preserved.",
        )
        st.caption("YuNet deep-learning face detection and LBF landmarks run locally on CPU. The largest face is treated as primary.")
        st.markdown(
            '<div class="lb-setting-pills"><span>YuNet</span><span>LBF 68</span><span>CPU</span></div>',
            unsafe_allow_html=True,
        )

if upload is not None:
    st.markdown(section("02", "Run", "Process sampled frames"), unsafe_allow_html=True)
    if st.button("Start analysis", type="primary", use_container_width=True):
        suffix = Path(upload.name).suffix or ".mp4"
        with tempfile.TemporaryDirectory(prefix="lipbloom-") as temp_dir:
            input_path = Path(temp_dir) / f"input{suffix}"
            output_path = Path(temp_dir) / "lipbloom_annotated.mp4"
            input_path.write_bytes(upload.getvalue())
            bar = st.progress(0, text="Preparing video…")

            def _report(fraction):
                bounded = max(0.0, min(1.0, float(fraction)))
                bar.progress(bounded, text=f"Analyzing sampled frames · {bounded:.0%}")

            try:
                result = process_video(input_path, output_path, sample_every, max_width, _report)
                st.session_state["lipbloom_result"] = result
                st.session_state["lipbloom_video"] = output_path.read_bytes()
                bar.progress(1.0, text="Analysis complete")
                st.success("Analysis complete. The measurements below come from the sampled frames in this run.")
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")

result = st.session_state.get("lipbloom_result")
if result:
    df, summary, meta = result["features"], result["summary"], result["metadata"]
    st.markdown(
        section("03", "Summary", "Analysis workspace", "Values are computed from this clip. Missing faces stay missing."),
        unsafe_allow_html=True,
    )
    st.markdown(context_line(meta), unsafe_allow_html=True)
    st.markdown(
        metric_board(
            [
                ("Face detection", f"{summary['detection_rate']:.1%}", f"{summary['detected_frames']} of {summary['sampled_frames']} sampled frames"),
                ("Analyzed frames", f"{meta['processed_frames']:,}", f"{meta['frame_count']:,} frames in the source"),
                ("Mean opening ratio", format_metric(summary["mean_opening_ratio"], ".3f"), "Height / width"),
                ("Processing speed", with_unit(meta.get("processed_fps"), ".1f", "fps"), with_unit(meta.get("processing_seconds"), ".1f", "elapsed")),
            ]
        ),
        unsafe_allow_html=True,
    )
    st.markdown(
        metric_board(
            [
                ("Max opening ratio", format_metric(summary["max_opening_ratio"], ".3f"), "Largest detected opening"),
                ("High-activity samples", f"{summary['high_activity_samples']:,}", "Above the clip's 70th percentile speed"),
                ("Movement frequency", with_unit(summary["estimated_movement_frequency_hz"], ".2f", "Hz"), "Shown when at least two opening peaks exist"),
                ("Mean smoothness", format_metric(summary["mean_movement_smoothness"], ".3f"), "1 / (1 + |acceleration|)"),
            ]
        ),
        unsafe_allow_html=True,
    )

    st.markdown(section("04", "Review", "Annotated video and lip previews"), unsafe_allow_html=True)
    preview_left, preview_right = st.columns([1.15, 0.85], gap="medium")
    with preview_left:
        with st.container(border=True):
            st.markdown('<p class="lb-panel-label"><span>04.1</span> Annotated video</p>', unsafe_allow_html=True)
            st.video(st.session_state["lipbloom_video"])
    with preview_right:
        with st.container(border=True):
            st.markdown('<p class="lb-panel-label"><span>04.2</span> Latest detected mouth</p>', unsafe_allow_html=True)
            valid_crops = [item for item in result["mouth_crops"] if item is not None]
            valid_masks = [item for item in result["segmented_crops"] if item is not None]
            valid_upper = [item for item in result["upper_lip_crops"] if item is not None]
            valid_lower = [item for item in result["lower_lip_crops"] if item is not None]
            if valid_crops:
                crop_col, mask_col = st.columns(2)
                crop_col.image(valid_crops[-1], channels="BGR", caption="Mouth ROI")
                mask_col.image(valid_masks[-1], channels="BGR", caption="Outer mouth mask")
                upper_col, lower_col = st.columns(2)
                upper_col.image(valid_upper[-1], channels="BGR", caption="Upper lip region")
                lower_col.image(valid_lower[-1], channels="BGR", caption="Lower lip region")
            else:
                st.info("No face was detected in sampled frames.")

    st.markdown(
        section(
            "05",
            "Time series",
            "Lip movement over time",
            "Breaks in a line are sampled frames without a detected face or lip measurement.",
        ),
        unsafe_allow_html=True,
    )
    chart_left, chart_right = st.columns(2, gap="medium")
    charts = [
        ("mouth_opening_ratio", "Mouth opening ratio", "Height / width"),
        ("mouth_width_face_ratio", "Lip width (normalized)", "Width / face width"),
        ("mouth_height_face_ratio", "Mouth height (normalized)", "Height / face width"),
        ("mouth_center_speed_norm_per_s", "Mouth center velocity", "Normalized units / second"),
        ("opening_velocity_per_s", "Opening / closing velocity", "Ratio / second"),
        ("upper_lip_y_norm", "Upper lip position", "Normalized image y"),
        ("lower_lip_y_norm", "Lower lip position", "Normalized image y"),
        ("movement_smoothness", "Movement smoothness", "1 / (1 + |acceleration|)"),
    ]
    for index, (column, title, y_label) in enumerate(charts):
        target = chart_left if index % 2 == 0 else chart_right
        target.plotly_chart(chart(df, column, title, y_label), use_container_width=True)

    st.markdown(section("06", "Export", "Measurements and downloads"), unsafe_allow_html=True)
    with st.expander("Measurements and metadata", expanded=False):
        st.caption("Per-frame geometric features. Empty cells are undetected frames, not filled-in values.")
        st.dataframe(df, use_container_width=True, hide_index=True, height=420)
        st.json({"video": meta, "summary": summary})

    download_video, download_table = st.columns(2, gap="medium")
    with download_video:
        st.download_button(
            "Download annotated video",
            st.session_state["lipbloom_video"],
            "lipbloom_annotated.mp4",
            "video/mp4",
            type="primary",
            use_container_width=True,
        )
    with download_table:
        st.download_button(
            "Export feature table (CSV)",
            df.to_csv(index=False).encode(),
            "lipbloom_features.csv",
            "text/csv",
            use_container_width=True,
        )
    st.caption("Activity labels and opening thresholds are geometric, clip-relative indicators. They do not identify words or phonemes.")
elif upload is None:
    st.markdown(empty_state(), unsafe_allow_html=True)
else:
    st.info("This file is ready. Choose the sampling settings, then select **Start analysis**.")
