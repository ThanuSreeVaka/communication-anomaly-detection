import streamlit as st
from ml_logic import build_baseline, anomaly_score

# ------------------------
# Page Config
# ------------------------
st.set_page_config(
    page_title="Communication Anomaly Detector",
    page_icon="🧠",
    layout="centered"
)

# ------------------------
# Custom CSS for gradient, buttons, footer
# ------------------------
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);
        color: #1f1f1f;
        font-family: 'Segoe UI', sans-serif;
    }
    .stApp {
        padding: 2rem;
    }
    h1, h2, h3 {
        color: #ffffff;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.3);
    }

    /* Light button style for Analyze */
    .stButton button {
        background-color: #ffdab9;  /* light peach */
        color: #1f1f1f;
        font-weight: bold;
        border-radius: 8px;
        padding: 8px 20px;
    }
    .stButton button:hover {
        background-color: #ffc299;  /* slightly darker on hover */
        color: #1f1f1f;
    }

    /* Text input styling */
    .stTextInput input, .stTextArea textarea {
        border-radius: 8px;
        padding: 10px;
    }

    /* Semi-transparent progress bar */
    .progress-bar {
        background-color: rgba(255, 255, 255, 0.3);
    }
    </style>
""", unsafe_allow_html=True)

# ------------------------
# Initialize session state
# ------------------------
if 'page' not in st.session_state:
    st.session_state.page = "input"

if 'score' not in st.session_state:
    st.session_state.score = None

# ------------------------
# Navigation functions
# ------------------------
def go_to_result():
    st.session_state.page = "result"

def go_to_input():
    st.session_state.page = "input"

# ------------------------
# Page 1: Input
# ------------------------
if st.session_state.page == "input":
    st.title("🧠 Communication Anomaly Detector")
    st.write("Detect unusual shifts in communication style. Paste previous messages and analyze the new one.")

    st.subheader("📜 Baseline Messages")
    baseline_text = st.text_area(
        "Enter previous messages (one per line)",
        height=150
    )

    st.subheader("💬 New Message")
    new_message = st.text_input("Enter the new message")

    st.markdown("---")
    if st.button("🔍 Analyze"):
        if not baseline_text or not new_message:
            st.warning("⚠️ Please provide both baseline messages and a new message.")
        else:
            past_messages = [m.strip() for m in baseline_text.split("\n") if m.strip()]
            baseline = build_baseline(past_messages)
            score = anomaly_score(baseline, new_message)
            st.session_state.score = score
            go_to_result()

# ------------------------
# Page 2: Result
# ------------------------
elif st.session_state.page == "result":
    score = st.session_state.score
    st.title("📊 Analysis Result")

    # Score display
    st.metric("Anomaly Score", value=score)

    # Big colored panel for anomaly
    if score < 0.3:
        st.markdown("<h2 style='color:#00ff6a;'>✅ Low Anomaly — Communication is consistent 😊</h2>", unsafe_allow_html=True)
        st.balloons()
    elif score < 0.6:
        st.markdown("<h2 style='color:#ffd166;'>⚠️ Moderate Anomaly — Noticeable change detected 🤔</h2>", unsafe_allow_html=True)
    else:
        st.markdown("<h2 style='color:#ff6b6b;'>🚨 High Anomaly — Significant communication shift 😱</h2>", unsafe_allow_html=True)

    # Progress bar
    st.write("Anomaly Score Meter:")
    progress = int(score * 100)
    st.progress(progress)

    # Explanation panel
    st.markdown(f"""
    <div style="padding:15px; background-color:rgba(255,255,255,0.2); border-radius:10px; margin-top:10px; color:#1f1f1f;">
    <b>How to interpret this?</b><br>
    - Low → Normal conversation style<br>
    - Medium → Emotional or contextual change<br>
    - High → Possible distress, anger, or disengagement
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.button("🔙 Back", on_click=go_to_input)

# ------------------------
# Footer (Colorful)
# ------------------------
st.markdown("""
<div style="text-align:center; margin-top:20px; font-weight:bold; font-size:16px;">
<span style="color:#000000;">Built for Radiothon • Lightweight ML • Privacy-friendly • Demo-ready</span>  
<span style="color:#ff69b4;">🚀</span>
</div>
""", unsafe_allow_html=True)
