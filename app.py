import hashlib
import html
import io
import textwrap

import streamlit as st
from PIL import Image

from ocr import extract_text
from model.predict import inference


st.set_page_config(
    page_title="SpamGuard Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render(markup: str) -> None:
    lines = [line.strip() for line in textwrap.dedent(markup).splitlines()]
    st.markdown("\n".join(line for line in lines if line), unsafe_allow_html=True)


def card_title(title: str, subtitle: str) -> None:
    render(f"""
    <div class="card-title">{title}</div>
    <div class="card-sub">{subtitle}</div>
    """)


def empty_state(icon: str, text: str) -> None:
    render(f"""
    <div class="empty">
    <div class="empty-icon">{icon}</div>
    <div>{text}</div>
    </div>
    """)


@st.cache_resource
def ocr_is_available() -> bool:
    try:
        import pytesseract

        pytesseract.get_tesseract_version()
        return True
    except Exception:
        return False


defaults = {
    "current_image_id": None,
    "extracted_text": "",
    "ocr_error": "",
    "prediction": None,
    "history": [],
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


render("""
<style>
.stApp { background: #0B1120; color: #E2E8F0; }
.block-container { padding-top: 1.4rem; padding-bottom: 1.5rem; max-width: 1500px; }

header[data-testid="stHeader"] { background: transparent; }
.stAppDeployButton, #MainMenu, footer { display: none !important; }

[data-testid="stSidebar"] { background: #0F172A; border-right: 1px solid #1E293B; }

h1, h2, h3, h4 { color: #F8FAFC !important; }
p, label, span { color: #CBD5E1; }

.brand { font-size: 24px; font-weight: 800; color: #F8FAFC; }
.brand-sub { font-size: 11px; color: #64748B; letter-spacing: 1px; margin-top: 4px; }
.side-title { font-size: 11px; letter-spacing: 1.5px; color: #64748B; margin: 22px 0 10px 0; font-weight: 700; }
.step { display: flex; gap: 10px; align-items: flex-start; margin-bottom: 10px; font-size: 13px; color: #CBD5E1; }
.step-num { background: #1E3A8A; color: #BFDBFE; border-radius: 50%; min-width: 22px; height: 22px;
            display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; }
.status { display: flex; align-items: center; gap: 8px; font-size: 13px; margin-bottom: 8px; color: #CBD5E1; }
.dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.dot.ok { background: #4ADE80; box-shadow: 0 0 8px #4ADE80; }
.dot.bad { background: #FB7185; box-shadow: 0 0 8px #FB7185; }

.page-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.page-title { font-size: 26px; font-weight: 800; color: #F8FAFC; }
.page-sub { color: #8493A8; font-size: 13px; margin-top: 2px; }
.badge { padding: 6px 13px; border-radius: 20px; font-size: 12px; font-weight: 700; border: 1px solid; }
.badge.ok { background: #12352D; color: #4ADE80; border-color: #216348; }
.badge.bad { background: #351C29; color: #FB7185; border-color: #80354A; }

.metric { background: #151F31; border: 1px solid #26364D; border-radius: 12px; padding: 12px 16px; }
.metric-label { color: #8FA1B8; font-size: 11px; letter-spacing: 1px; font-weight: 600; }
.metric-value { color: #F8FAFC; font-size: 24px; font-weight: 800; margin-top: 2px; }
.metric-value.spam { color: #FB7185; }
.metric-value.ham { color: #4ADE80; }

[class*="st-key-card_"] {
    background: #151F31 !important;
    border: 1px solid #26364D !important;
    border-radius: 14px !important;
    padding: 10px 6px !important;
    min-height: 600px;
}
.card-title { color: #F1F5F9; font-size: 16px; font-weight: 700; }
.card-sub { color: #8191A8; font-size: 12px; margin: 2px 0 10px 0; }

.empty { text-align: center; color: #64748B; font-size: 14px; padding: 46px 10px; border: 1px dashed #2B3C55;
         border-radius: 12px; }
.empty-icon { font-size: 30px; margin-bottom: 8px; }

[data-testid="stFileUploader"] section { background: #101B2C; border: 1px dashed #3B5271; border-radius: 12px; }
[data-testid="stImage"] img { max-height: 400px; object-fit: contain; border-radius: 10px; }
[data-testid="stCaptionContainer"] { overflow: hidden; text-overflow: ellipsis; }
.stTextArea textarea { background: #101B2C !important; color: #E2E8F0 !important;
                       border: 1px solid #344763 !important; border-radius: 10px !important; }
.stButton > button { border-radius: 10px; min-height: 42px; font-weight: 700; }
.stButton > button[kind="primary"] { background: #2563EB; border: none; color: white; }
.stButton > button[kind="primary"]:hover { background: #1D4ED8; color: white; }
.stButton > button[kind="secondary"] { background: #1B2840; border: 1px solid #2F4363; color: #CBD5E1; }

.verdict { display: flex; justify-content: space-between; align-items: center; gap: 18px;
           border-radius: 12px; padding: 16px 20px; margin-top: 12px; }
.verdict.spam { background: #351C29; border: 1px solid #80354A; }
.verdict.ham { background: #12352D; border: 1px solid #216348; }
.verdict-title { font-size: 22px; font-weight: 800; }
.verdict.spam .verdict-title { color: #FB7185; }
.verdict.ham .verdict-title { color: #4ADE80; }
.verdict-text { margin-top: 4px; font-size: 13px; }
.verdict.spam .verdict-text { color: #FCA5A5; }
.verdict.ham .verdict-text { color: #86EFAC; }
.v-conf { min-width: 150px; text-align: right; }
.conf-value { font-size: 28px; font-weight: 800; color: #F8FAFC; }
.conf-note { color: #94A3B8; font-size: 11px; }
.bar { background: #0B1120; border-radius: 8px; height: 9px; overflow: hidden; margin: 6px 0 4px 0; }
.bar-fill { height: 100%; border-radius: 8px; }
.bar-fill.spam { background: linear-gradient(90deg, #BE3455, #FB7185); }
.bar-fill.ham { background: linear-gradient(90deg, #16A34A, #4ADE80); }

.words-label { color: #64748B; font-size: 11px; letter-spacing: 1px; font-weight: 700; margin: 12px 0 4px 0; }
.tag { display: inline-block; background: #202F46; border: 1px solid #344763; color: #BBD4F8;
       padding: 5px 10px; border-radius: 8px; margin: 3px 5px 3px 0; font-size: 12px; }

.hitem { background: #151F31; border: 1px solid #26364D; border-radius: 10px; padding: 10px 12px; margin-bottom: 8px; }
.hrow { display: flex; justify-content: space-between; align-items: center; }
.hconf { color: #94A3B8; font-size: 12px; font-weight: 600; }
.hsnip { color: #94A3B8; font-size: 12px; margin-top: 6px; line-height: 1.4; }
.pill { padding: 2px 9px; border-radius: 10px; font-size: 11px; font-weight: 700; }
.pill.spam { background: #351C29; color: #FB7185; }
.pill.ham { background: #12352D; color: #4ADE80; }
</style>
""")


ocr_ok = ocr_is_available()

with st.sidebar:
    side_history = st.session_state.history

    render("""
    <div class="brand">🛡️ SpamGuard</div>
    <div class="brand-sub">INTELLIGENT MESSAGE SECURITY</div>
    <div class="side-title">SYSTEM STATUS</div>
    """)

    ocr_class = "ok" if ocr_ok else "bad"
    ocr_label = "OCR engine ready" if ocr_ok else "OCR engine not found"
    render(f"""
    <div class="status"><span class="dot {ocr_class}"></span>{ocr_label}</div>
    <div class="status"><span class="dot ok"></span>ML model loaded</div>
    <div class="side-title">RECENT SCANS ({len(side_history)})</div>
    """)

    if not side_history:
        st.caption("Analyzed messages will be listed here.")
    else:
        items = ""
        for item in list(reversed(side_history))[:8]:
            snippet = html.escape(item["text"][:70]) + ("…" if len(item["text"]) > 70 else "")
            items += (
                f'<div class="hitem">'
                f'<div class="hrow"><span class="pill {item["label"]}">{item["label"].upper()}</span>'
                f'<span class="hconf">{item["confidence"] * 100:.1f}%</span></div>'
                f'<div class="hsnip">{snippet}</div>'
                f'</div>'
            )
        render(items)

        st.write("")
        if st.button("Clear history", width="stretch"):
            st.session_state.history = []
            st.session_state.prediction = None
            st.rerun()


badge_class = "ok" if ocr_ok else "bad"
badge_text = "● SYSTEM ONLINE" if ocr_ok else "● OCR UNAVAILABLE"

render(f"""
<div class="page-head">
<div>
<div class="page-title">Dashboard</div>
<div class="page-sub">Upload a screenshot and find out if the message is spam.</div>
</div>
<div class="badge {badge_class}">{badge_text}</div>
</div>
""")

if not ocr_ok:
    st.error(
        "Tesseract OCR was not found. Install it and add it to PATH, "
        "or set the TESSERACT_CMD environment variable."
    )


history = st.session_state.history

total = len(history)
spam_count = sum(1 for item in history if item["label"] == "spam")
ham_count = total - spam_count
last_conf = f'{history[-1]["confidence"] * 100:.1f}%' if history else "—"

metrics = [
    ("TOTAL ANALYZED", total, ""),
    ("SPAM DETECTED", spam_count, "spam"),
    ("HAM MESSAGES", ham_count, "ham"),
    ("LAST CONFIDENCE", last_conf, ""),
]

for column, (label, value, style) in zip(st.columns(4), metrics):
    with column:
        render(f"""
        <div class="metric">
        <div class="metric-label">{label}</div>
        <div class="metric-value {style}">{value}</div>
        </div>
        """)

st.write("")

left, right = st.columns([1, 1.25], gap="large")

uploaded_file = None
image_id = None

with left:
    with st.container(border=True, key="card_upload"):

        card_title("1 · Upload screenshot", "PNG or JPG. The text is read automatically.")

        uploaded_file = st.file_uploader(
            "Screenshot",
            type=["png", "jpg", "jpeg"],
            key="uploader",
            label_visibility="collapsed",
        )

        if uploaded_file is not None:

            image_bytes = uploaded_file.getvalue()
            image_id = hashlib.sha256(image_bytes).hexdigest()
            image = Image.open(io.BytesIO(image_bytes))

            if image_id != st.session_state.current_image_id:
                st.session_state.current_image_id = image_id
                st.session_state.prediction = None
                st.session_state.extracted_text = ""
                st.session_state.ocr_error = ""

                with st.spinner("Reading the image..."):
                    try:
                        st.session_state.extracted_text = extract_text(image)
                    except Exception as error:
                        st.session_state.ocr_error = str(error)

            st.image(image, width="stretch")
            short_name = uploaded_file.name if len(uploaded_file.name) <= 32 else uploaded_file.name[:29] + "…"
            st.caption(f"{short_name} · {image.width} × {image.height}px")

        else:
            st.session_state.current_image_id = None
            st.session_state.extracted_text = ""
            st.session_state.ocr_error = ""
            st.session_state.prediction = None


with right:
    with st.container(border=True, key="card_review"):

        card_title("2 · Review & analyze", "Fix any OCR mistake, then classify the message.")

        if uploaded_file is None:
            empty_state("📝", "The extracted text and the result will appear here")

        else:
            if st.session_state.ocr_error:
                st.error(f"OCR error: {st.session_state.ocr_error}")
            elif not st.session_state.extracted_text.strip():
                st.warning(
                    "No readable text was found. Try a clearer screenshot, "
                    "or type the message below."
                )

            edited_text = st.text_area(
                "Message",
                value=st.session_state.extracted_text,
                height=170,
                key=f"editor_{image_id}",
                label_visibility="collapsed",
            )

            if st.button("Analyze message →", type="primary", width="stretch"):

                if not edited_text.strip():
                    st.warning("The message is empty.")
                else:
                    with st.spinner("Analyzing..."):
                        try:
                            prediction = inference(edited_text)

                            st.session_state.prediction = prediction
                            st.session_state.history.append(
                                {
                                    "text": edited_text.strip().replace("\n", " "),
                                    "label": prediction["label"].lower(),
                                    "confidence": max(
                                        0.0, min(float(prediction["confidence"]), 1.0)
                                    ),
                                }
                            )
                            st.rerun()

                        except Exception as error:
                            st.error(f"Prediction error: {error}")

            result = st.session_state.prediction

            if result:

                label = result["label"].lower()
                confidence = max(0.0, min(float(result["confidence"]), 1.0))
                percent = confidence * 100

                if label == "spam":
                    title = "🚨 SPAM DETECTED"
                    text = "Suspicious message. Do not click any link or reply."
                else:
                    title = "✓ HAM MESSAGE"
                    text = "This message looks normal."

                render(f"""
                <div class="verdict {label}">
                <div>
                <div class="verdict-title">{title}</div>
                <div class="verdict-text">{text}</div>
                </div>
                <div class="v-conf">
                <div class="conf-value">{percent:.1f}%</div>
                <div class="bar"><div class="bar-fill {label}" style="width:{percent:.1f}%"></div></div>
                <div class="conf-note">Model confidence</div>
                </div>
                </div>
                """)

                top_words = result.get("top_words", [])

                if top_words:
                    tags = "".join(
                        f'<span class="tag">{html.escape(str(word))} · {score}</span>'
                        for word, score in top_words
                    )
                    render(f"""
                    <div class="words-label">WORDS THAT INFLUENCED THE DECISION</div>
                    <div>{tags}</div>
                    """)