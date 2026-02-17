import streamlit as st
import numpy as np
from PIL import Image
import tensorflow as tf
import json
from tensorflow.keras.applications.efficientnet import preprocess_input
from disease_info import DISEASE_INFO   # your disease explanation dictionary


# ---------------------------------------------------------
# PAGE THEME + CUSTOM CSS
# ---------------------------------------------------------
st.set_page_config(page_title="Leaf Disease Detection", layout="wide")

st.markdown("""
<style>

    body, .main, .block-container {
        background-color: #EAF7F0 !important;
        color: #1A1A1A !important;
        font-family: "Segoe UI", sans-serif;
    }

    [data-testid="stAppViewContainer"],
    [data-testid="stAppViewBlockContainer"] {
        background-color: #EAF7F0 !important;
    }

    .app-title {
        text-align: center;
        font-size: 38px;
        font-weight: 800;
        color: #135D3B !important;
        margin-top: 10px;
    }

    .app-subtitle {
        text-align: center;
        font-size: 15px;
        color: #2E6B4F !important;
        margin-bottom: 25px;
    }

    .top-bar {
        background-color: #FFFFFF !important;
        border-radius: 12px;
        padding: 12px 20px;
        box-shadow: 0px 3px 10px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }

    .card {
        background-color: #FFFFFF !important;
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.08);
        color: #000 !important;
    }

    .section-title {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 6px;
        color: #0A3E2E !important;
    }

    ul li {
        font-size: 14px;
        color: #000 !important;
    }

    .error-card {
        background-color: #FFE2E2;
        padding: 14px;
        border-radius: 10px;
        border-left: 4px solid #D64545;
        color: #6E1A1A !important;
        font-weight: 500;
        margin-top: 10px;
    }

    /* FIX FILE UPLOADER COLORS */
    [data-testid="stFileUploader"] > div > div {
        background-color: #135D3B !important;
        color: white !important;
        border-radius: 10px !important;
        border: 1px solid #0E4A2F !important;
    }

    /* DETECT BUTTON STYLING */
    .stButton > button {
        background-color: #2E8B57 !important;
        color: white !important;
        border-radius: 8px !important;
        padding: 10px 22px !important;
        font-size: 15px !important;
        font-weight: 600 !important;
        border: none !important;
        transition: 0.2s ease-in-out;
    }

    .stButton > button:hover {
        background-color: #256F43 !important;
        transform: scale(1.03);
    }

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# LOAD MODEL + LABELS
# ---------------------------------------------------------
MODEL_PATH = "best_model.h5"
LABELS_PATH = "labels.json"

model = tf.keras.models.load_model(MODEL_PATH, compile=False)

with open(LABELS_PATH, "r") as f:
    LABELS = json.load(f)


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------
st.markdown("<div class='app-title'>Leaf Disease Detection</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='app-subtitle'>Upload a leaf image to detect diseases and get expert recommendations.</div>",
    unsafe_allow_html=True
)

st.markdown("<div class='top-bar'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------
left, right = st.columns([1, 1.4], gap="large")


# ---------------------------------------------------------
# LEFT: IMAGE UPLOAD CARD
# ---------------------------------------------------------
with left:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("**Upload Leaf Image**")

    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"])
    detect_btn = st.button("Detect Disease")

    img = None
    if uploaded_file:
        img = Image.open(uploaded_file).convert("RGB")
        st.image(img, caption="Preview", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# RIGHT: RESULT CARD
# ---------------------------------------------------------
with right:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("### Detection Result")

    if detect_btn:

        if img is None:
            st.markdown(
                "<div class='error-card'>⚠️ Please upload a leaf image first.</div>",
                unsafe_allow_html=True
            )

        else:
            # PREPROCESS FOR EFFICIENTNET
            resized = img.resize((224, 224))
            arr = np.array(resized)
            arr = np.expand_dims(arr, axis=0)
            arr = preprocess_input(arr)

            pred = model.predict(arr)[0]
            idx = int(np.argmax(pred))
            conf = float(pred[idx]) * 100
            label = LABELS[idx]

            UNKNOWN_THRESHOLD = 20.0

            if conf < UNKNOWN_THRESHOLD:
                st.markdown(
                    "<div class='error-card'>⚠️ Unable to confidently identify this leaf. "
                    "It may be outside the trained dataset.</div>",
                    unsafe_allow_html=True
                )

            else:
                info = DISEASE_INFO.get(label, None)

                st.markdown(f"## 🍃 {label.replace('_', ' ')}")

                st.markdown(
                    f"**Type:** {info['type']} &nbsp;&nbsp;&nbsp; "
                    f"**Severity:** {info['severity']} &nbsp;&nbsp;&nbsp; "
                    f"**Confidence:** {conf:.1f}%"
                )

                st.markdown("<h4 class='section-title'>Symptoms</h4>", unsafe_allow_html=True)
                for s in info["symptoms"]:
                    st.markdown(f"- {s}")

                st.markdown("<h4 class='section-title'>Possible Causes</h4>", unsafe_allow_html=True)
                for c in info["causes"]:
                    st.markdown(f"- {c}")

                st.markdown("<h4 class='section-title'>Treatment</h4>", unsafe_allow_html=True)
                for t in info["treatment"]:
                    st.markdown(f"- {t}")

    else:
        st.markdown(
            "<span style='opacity:0.7;'>Upload a leaf image, then click <b>Detect Disease</b>.</span>",
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)
