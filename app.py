import streamlit as st
import hashlib
from PIL import Image

from ocr import extract_text
from model.predict import inference


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="SpamGuard Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "upload_version": 0,
    "current_image_id": None,
    "extracted_text": "",
    "prediction": None,
    "total_scans": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# DARK DASHBOARD CSS
# ==========================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background: #0B1120;
    color: #E2E8F0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

[data-testid="stSidebar"] * {
    color: #CBD5E1;
}

/* Hide default header */

header {
    background: transparent;
}

/* Typography */

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #94A3B8;
}

/* Dashboard header */

.dashboard-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0 25px 0;
}

.dashboard-title {
    font-size: 30px;
    font-weight: 750;
    color: #F8FAFC;
}

.dashboard-subtitle {
    color: #8493A8;
    font-size: 14px;
    margin-top: 5px;
}

.status-badge {
    display: inline-block;
    background: #12352D;
    color: #4ADE80;
    border: 1px solid #216348;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

/* Metric cards */

.metric-card {
    background: #151F31;
    border: 1px solid #26364D;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #8FA1B8;
    font-size: 13px;
    margin-bottom: 12px;
}

.metric-value {
    color: #F8FAFC;
    font-size: 27px;
    font-weight: 750;
}

.metric-description {
    color: #64748B;
    font-size: 12px;
    margin-top: 7px;
}

/* Panels */

.panel {
    background: #151F31;
    border: 1px solid #26364D;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 15px;
}

.panel-title {
    color: #F1F5F9;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 5px;
}

.panel-subtitle {
    color: #8191A8;
    font-size: 12px;
    margin-bottom: 18px;
}

/* Result cards */

.spam-result {
    background: #351C29;
    border: 1px solid #80354A;
    border-radius: 14px;
    padding: 24px;
}

.ham-result {
    background: #12352D;
    border: 1px solid #216348;
    border-radius: 14px;
    padding: 24px;
}

.spam-result h2 {
    color: #FB7185 !important;
    font-size: 23px;
}

.ham-result h2 {
    color: #4ADE80 !important;
    font-size: 23px;
}

/* Important words */

.word-tag {
    display: inline-block;
    background: #202F46;
    border: 1px solid #344763;
    color: #BBD4F8;
    padding: 7px 12px;
    border-radius: 7px;
    margin: 4px;
    font-size: 13px;
}

/* Buttons */

.stButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 43px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

/* Upload */

[data-testid="stFileUploader"] {
    background: #111D30;
    border: 1px dashed #3B5271;
    border-radius: 12px;
    padding: 15px;
}

/* Text area */

.stTextArea textarea {
    background: #101B2C !important;
    color: #E2E8F0 !important;
    border: 1px solid #344763 !important;
    border-radius: 9px !important;
}

/* Divider */

hr {
    border-color: #26364D;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748B;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 15px 5px 30px 5px;">

        <div style="font-size:25px; font-weight:800; color:#F8FAFC;">
            🛡️ SpamGuard
        </div>

        <div style="font-size:11px; color:#64748B; margin-top:5px;">
            INTELLIGENT MESSAGE SECURITY
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### WORKSPACE")

    st.markdown("🔹  Dashboard")

    st.markdown("🔹  Message Analysis")

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.markdown("""
    <div style="
        background:#12352D;
        padding:12px;
        border-radius:9px;
        color:#4ADE80;
        font-size:13px;
    ">
        ● OCR Engine Active
        <br><br>
        ● ML Model Loaded
        <br><br>
        ● System Ready
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("SpamGuard v1.0")
    st.caption("OCR + NLP + Machine Learning")


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="dashboard-header">

    <div>
        <div class="dashboard-title">Dashboard</div>
        <div class="dashboard-subtitle">
            Monitor and analyze suspicious messages.
        </div>
    </div>

    <div class="status-badge">
        ● SYSTEM ONLINE
    </div>

</div>
""", unsafe_allow_html=True)


# ==========================================
# GET CURRENT METRICS
# ==========================================

result = st.session_state.prediction

last_label = "—"
last_confidence = "—"

if result:
    last_label = result["label"].upper()
    last_confidence = f'{float(result["confidence"]) * 100:.2f}%'


# ==========================================
# OVERVIEW CARDS
# ==========================================

st.markdown("### Overview")

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL ANALYZED</div>
        <div class="metric-value">{st.session_state.total_scans}</div>
        <div class="metric-description">Completed classifications</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">LAST DETECTION</div>
        <div class="metric-value">{last_label}</div>
        <div class="metric-description">Latest message classification</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">MODEL CONFIDENCE</div>
        <div class="metric-value">{last_confidence}</div>
        <div class="metric-description">Confidence of latest prediction</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()


# ==========================================
# UPLOAD SECTION
# ==========================================

st.markdown("### Message Analysis")

left, right = st.columns([1, 1], gap="large")

with left:

    st.markdown("""
    <div class="panel">

        <div class="panel-title">Upload Screenshot</div>

        <div class="panel-subtitle">
            Upload an SMS screenshot to start the detection process.
        </div>

    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose image",
        type=["png", "jpg", "jpeg"],
        key=f"uploader_{st.session_state.upload_version}"
    )


# ==========================================
# IMAGE PROCESSING
# ==========================================

if uploaded_file is not None:

    image_bytes = uploaded_file.getvalue()

    image_id = hashlib.sha256(image_bytes).hexdigest()

    # Reset old analysis when image changes

    if image_id != st.session_state.current_image_id:

        st.session_state.current_image_id = image_id
        st.session_state.extracted_text = ""
        st.session_state.prediction = None

    image = Image.open(uploaded_file).copy()

    with left:

        st.image(
            image,
            caption=uploaded_file.name,
            use_container_width=True
        )

        st.caption(
            f"Image dimensions: {image.width} × {image.height}"
        )

        extract_clicked = st.button(
            "Extract Message Text",
            use_container_width=True,
            type="primary"
        )

    # ======================================
    # OCR
    # ======================================

    if extract_clicked:

        with st.spinner("Extracting message text..."):

            try:

                extracted = extract_text(image)

                st.session_state.extracted_text = extracted
                st.session_state.prediction = None

            except Exception as error:

                st.error(f"OCR Error: {error}")

    # ======================================
    # RIGHT PANEL
    # ======================================

    with right:

        st.markdown("""
        <div class="panel">

            <div class="panel-title">Extracted Message</div>

            <div class="panel-subtitle">
                Review and edit the extracted text before classification.
            </div>

        </div>
        """, unsafe_allow_html=True)

        if st.session_state.extracted_text:

            editor_key = f"editor_{image_id}"

            edited_text = st.text_area(
                "Message content",
                value=st.session_state.extracted_text,
                height=220,
                key=editor_key
            )

            analyze_clicked = st.button(
                "Analyze Message →",
                use_container_width=True,
                type="primary"
            )

            # ==================================
            # CLASSIFICATION
            # ==================================

            if analyze_clicked:

                if not edited_text.strip():

                    st.warning("Please enter a message.")

                else:

                    with st.spinner("Analyzing message..."):

                        try:

                            prediction = inference(edited_text)

                            st.session_state.prediction = prediction
                            st.session_state.total_scans += 1

                        except Exception as error:

                            st.error(f"Prediction Error: {error}")

        else:

            st.info(
                "Upload a screenshot and click Extract Message Text "
                "to see the extracted content here."
            )


# ==========================================
# DETECTION RESULTS
# ==========================================

if st.session_state.prediction:

    result = st.session_state.prediction

    label = result["label"].lower()

    confidence = float(result["confidence"])
    confidence = max(0.0, min(confidence, 1.0))

    st.divider()

    st.markdown("### Detection Results")

    result_left, result_right = st.columns([1.2, 1])

    with result_left:

        if label == "spam":

            st.markdown("""
            <div class="spam-result">
                <h2>🚨 SPAM DETECTED</h2>
                <p style="color:#FCA5A5;">
                    This message has been classified as suspicious.
                </p>
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown("""
            <div class="ham-result">
                <h2>✓ HAM MESSAGE</h2>
                <p style="color:#86EFAC;">
                    This message has been classified as normal.
                </p>
            </div>
            """, unsafe_allow_html=True)

    with result_right:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Model Confidence</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(
            f"<h1>{confidence * 100:.2f}%</h1>",
            unsafe_allow_html=True
        )

        st.progress(confidence)

        st.caption("Prediction confidence, not overall model accuracy.")


    # ======================================
    # IMPORTANT WORDS
    # ======================================

    top_words = result.get("top_words", [])

    if top_words:

        st.write("")

        st.markdown("### Important Words")

        words_html = ""

        for word, score in top_words:

            words_html += (
                f'<span class="word-tag">'
                f'{word} · {score}'
                f'</span>'
            )

        st.markdown(
            words_html,
            unsafe_allow_html=True
        )


# ==========================================
# NEW ANALYSIS
# ==========================================

st.divider()

if uploaded_file is not None:

    if st.button("＋ Start New Analysis", use_container_width=True):

        st.session_state.upload_version += 1
        st.session_state.current_image_id = None
        st.session_state.extracted_text = ""
        st.session_state.prediction = None

        st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    SPAMGUARD · AI MESSAGE DETECTION SYSTEM
    <br><br>
    Built with Python · OCR · NLP · Machine Learning
</div>
""", unsafe_allow_html=True)