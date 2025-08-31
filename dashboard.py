import os
from pathlib import Path
import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="AI Surveillance Alerts", layout="wide")

st.title("📹 AI Surveillance - Abandoned Object Alerts")
st.caption("Live alerts from detector. (Tip: Press 'q' in detector window to stop)")

alerts_dir = Path("alerts")
csv_path = alerts_dir / "alerts.csv"

# Sidebar controls
refresh = st.sidebar.number_input("Auto-refresh (seconds)", min_value=1, max_value=10, value=2, step=1)
top_n = st.sidebar.number_input("Show latest N alerts", min_value=5, max_value=200, value=30, step=5)

# ✅ proper auto-refresh (no flicker / no full reload)
st_autorefresh(interval=refresh * 1000, key="refresh")

if not csv_path.exists():
    st.info("⚠️ No alerts yet. Run `python main.py --source data/sample.mp4` to generate detections.")
else:
    df = pd.read_csv(csv_path)
    if df.empty:
        st.info("⚠️ Alerts CSV empty. Wait for detections…")
    else:
        # latest first
        df = df.sort_values("epoch", ascending=False).reset_index(drop=True)

        # sidebar filters
        classes = sorted(df["class"].astype(str).unique().tolist())
        sel_classes = st.sidebar.multiselect("Filter by class", classes, default=classes)

        min_conf = st.sidebar.slider("Min confidence", 0.0, 1.0, 0.4, 0.01)

        fdf = df[df["class"].isin(sel_classes)]
        fdf = fdf[fdf["confidence"] >= min_conf]

        st.write(f"Total alerts (filtered): **{len(fdf)}**")

        # show table (top N)
        st.dataframe(fdf.head(top_n), use_container_width=True)

        # show images in grid
        grid = st.container()
        ncols = 4
        rows = (min(top_n, len(fdf)) + ncols - 1) // ncols
        idx = 0
        for _ in range(rows):
            cols = grid.columns(ncols)
            for c in cols:
                if idx >= len(fdf):
                    break
                row = fdf.iloc[idx]
                img_path = row["image_path"]
                caption = f"{row['timestamp_iso']} | {row['class']} ({row['confidence']:.2f})"
                if os.path.exists(img_path):
                    c.image(img_path, caption=caption, use_container_width=True)
                else:
                    c.info(f"Missing: {img_path}")
                idx += 1




