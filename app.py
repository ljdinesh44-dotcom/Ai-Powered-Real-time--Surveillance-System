import streamlit as st
import os

st.set_page_config(page_title="📹 AI Surveillance", layout="wide")

st.title("📹 AI Surveillance - Abandoned Object Alerts")

alerts_dir = "alerts"

if not os.path.exists(alerts_dir):
    st.info("⚠️ No alerts yet. Run `python main.py --source data/sample.mp4` to generate detections.")
else:
    files = os.listdir(alerts_dir)
    if not files:
        st.info("⚠️ No alerts yet. Run `python main.py --source data/sample.mp4` to generate detections.")
    else:
        for file in sorted(files):
            if file.endswith((".jpg", ".png")):
                st.image(os.path.join(alerts_dir, file), caption=file)
