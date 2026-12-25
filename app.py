from pathlib import Path
import tempfile
import streamlit as st
from src.pipeline import process_video
from ui.styles import CSS
from ui.components import chart

st.set_page_config(page_title="LipBloom · Video analysis", page_icon="◉", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
st.markdown('<div class="hero"><div class="hero-row"><div class="brand-mark">LB</div><div><div class="eyebrow">Computer vision · movement lab</div><h1>LipBloom</h1><p>Thoughtful tools for measuring lip motion, frame by frame.</p></div><div class="hero-meta">LOCAL ANALYSIS&nbsp; · &nbsp;CPU READY</div></div></div>', unsafe_allow_html=True)
with st.sidebar:
    st.markdown("### Analysis settings")
    sample_every = st.select_slider("Analyze every Nth frame", options=[1,2,3,5], value=1, help="Output playback duration is preserved; larger values process faster.")
    max_width = st.select_slider("Processing width", options=[480,640,960,1280], value=960)
    st.caption("YuNet deep-learning face detection and LBF landmarks run locally on CPU; largest face is primary.")

st.markdown('<div class="section-kicker">01 / video source</div>', unsafe_allow_html=True)
upload = st.file_uploader("Choose a face-visible video", type=["mp4","mov","avi","mkv","m4v"])
if upload:
    st.video(upload)
    if st.button("Start analysis", type="primary", use_container_width=True):
        suffix = Path(upload.name).suffix or ".mp4"
        with tempfile.TemporaryDirectory(prefix="lipbloom-") as temp_dir:
            input_path = Path(temp_dir) / f"input{suffix}"
            output_path = Path(temp_dir) / "lipbloom_annotated.mp4"
            input_path.write_bytes(upload.getvalue())
            bar = st.progress(0, text="Preparing video…")
            try:
                result = process_video(input_path, output_path, sample_every, max_width, lambda x: bar.progress(x, text="Analyzing sampled frames…"))
                st.session_state["lipbloom_result"] = result
                st.session_state["lipbloom_video"] = output_path.read_bytes()
                st.success("Analysis complete.")
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")

result = st.session_state.get("lipbloom_result")
if result:
    df, summary, meta = result["features"], result["summary"], result["metadata"]
    st.markdown("## Analysis workspace")
    a,b,c,d = st.columns(4)
    a.metric("Face detection", f"{summary['detection_rate']:.1%}")
    b.metric("Analyzed frames", f"{meta['processed_frames']:,}")
    c.metric("Mean opening ratio", f"{summary['mean_opening_ratio']:.3f}" if summary['mean_opening_ratio'] is not None else "—")
    d.metric("Processing speed", f"{meta['processed_fps']:.1f} fps" if meta['processed_fps'] else "—")
    left,right = st.columns([1.15,.85])
    with left:
        st.markdown("### Annotated video")
        st.video(st.session_state["lipbloom_video"])
    with right:
        st.markdown("### Latest detected mouth crop")
        valid_crops = [x for x in result["mouth_crops"] if x is not None]
        valid_masks = [x for x in result["segmented_crops"] if x is not None]
        valid_upper = [x for x in result["upper_lip_crops"] if x is not None]
        valid_lower = [x for x in result["lower_lip_crops"] if x is not None]
        if valid_crops:
            crop_col, mask_col = st.columns(2)
            crop_col.image(valid_crops[-1], channels="BGR", caption="Mouth ROI")
            mask_col.image(valid_masks[-1], channels="BGR", caption="Outer mouth mask")
            upper_col, lower_col = st.columns(2)
            upper_col.image(valid_upper[-1], channels="BGR", caption="Upper lip region")
            lower_col.image(valid_lower[-1], channels="BGR", caption="Lower lip region")
        else: st.info("No face was detected in sampled frames.")
    st.markdown("## Lip movement over time")
    c1,c2 = st.columns(2)
    c1.plotly_chart(chart(df, "mouth_opening_ratio", "Mouth opening ratio", "height / width"), use_container_width=True)
    c2.plotly_chart(chart(df, "mouth_width_face_ratio", "Lip width (normalized)", "width / face width"), use_container_width=True)
    c1.plotly_chart(chart(df, "mouth_height_face_ratio", "Mouth height (normalized)", "height / face width"), use_container_width=True)
    c2.plotly_chart(chart(df, "mouth_center_speed_norm_per_s", "Mouth center velocity", "normalized units / second"), use_container_width=True)
    c1.plotly_chart(chart(df, "opening_velocity_per_s", "Opening / closing velocity", "ratio / second"), use_container_width=True)
    c2.plotly_chart(chart(df, "upper_lip_y_norm", "Upper lip position", "normalized image y"), use_container_width=True)
    c1.plotly_chart(chart(df, "lower_lip_y_norm", "Lower lip position", "normalized image y"), use_container_width=True)
    c2.plotly_chart(chart(df, "movement_smoothness", "Movement smoothness", "1 / (1 + |acceleration|)"), use_container_width=True)
    with st.expander("Measurements and metadata"):
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.json({"video":meta,"summary":summary})
    st.download_button("Download annotated video", st.session_state["lipbloom_video"], "lipbloom_annotated.mp4", "video/mp4", type="primary")
    st.download_button("Export feature table (CSV)", df.to_csv(index=False).encode(), "lipbloom_features.csv", "text/csv")
    st.caption("Activity labels and opening thresholds are geometric, clip-relative indicators. They do not identify words or phonemes.")
else:
    st.markdown("### From frames to measurements")
    st.markdown("68-point facial landmarks define a mouth region of interest. Lip geometry is measured per sampled frame, normalized by face width, and summarized over time.")
    st.info("Upload a face-visible video, choose the sampling settings, and select **Start analysis**.")
