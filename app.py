from __future__ import annotations

import io
import shutil
import tempfile
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image

from pipeline.ingestion import ingest
from pipeline.pipeline import run_pipeline

st.set_page_config(page_title="License Plate Masking", layout="wide")
st.title("Document License Plate Masking")
st.caption("Upload a document to automatically detect and mask vehicle license plates.")

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    mask_method = st.selectbox(
        "Masking method",
        options=["solid", "blur", "pixelate"],
        index=0,
    )
    car_conf = st.slider(
        "Car detection confidence",
        min_value=0.1,
        max_value=1.0,
        value=0.4,
        step=0.05,
    )
    plate_conf = st.slider(
        "Plate detection confidence",
        min_value=0.1,
        max_value=1.0,
        value=0.5,
        step=0.05,
    )
    plate_model = st.text_input(
        "Plate model path",
        value="models/license_plate_detector.pt",
    )

# File uploader
uploaded = st.file_uploader(
    "Upload a document",
    type=["pdf", "docx", "png", "jpg", "jpeg"],
)

process_btn = st.button("Process", type="primary")

if process_btn:
    if uploaded is None:
        st.warning("Please upload a document before clicking Process.")
    else:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir) / uploaded.name
            out_path = Path(tmp_dir) / f"redacted_{uploaded.name}"

            tmp_path.write_bytes(uploaded.getvalue())

            with st.spinner("Running detection and masking…"):
                try:
                    audit = run_pipeline(
                        input_path=tmp_path,
                        output_path=out_path,
                        mask_method=mask_method,
                        car_conf=car_conf,
                        plate_conf=plate_conf,
                        plate_model_path=plate_model,
                    )
                except FileNotFoundError as exc:
                    st.error(str(exc))
                    st.stop()
                except Exception as exc:
                    st.error(f"Processing failed: {exc}")
                    st.stop()

            # Load preview images
            original_pages = ingest(tmp_path)
            redacted_pages = ingest(out_path)

            original_preview = original_pages[0] if original_pages else None
            redacted_preview = redacted_pages[0] if redacted_pages else None

            # Two-column preview
            col_orig, col_redact = st.columns(2)
            with col_orig:
                st.subheader("Original")
                if original_preview:
                    st.image(original_preview, use_container_width=True)
            with col_redact:
                st.subheader("Redacted")
                if redacted_preview:
                    st.image(redacted_preview, use_container_width=True)

            # Detection summary
            total_plates = audit.total_detections()
            st.info(f"Total plates masked: **{total_plates}**")

            # Download button
            output_bytes = out_path.read_bytes()
            st.download_button(
                label="Download redacted file",
                data=output_bytes,
                file_name=f"redacted_{uploaded.name}",
                mime="application/octet-stream",
            )
