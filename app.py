# ===============================
# IMPORT LIBRARIES
# ===============================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ===============================
# PAGE CONFIG
# ===============================

st.set_page_config(
    page_title="YouTube Channel Analytics AI Dashboard",
    layout="wide"
)

# ===============================
# CUSTOM DARK THEME UI
# ===============================

st.markdown("""
<style>

/* Main App Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}

/* Header Title */
h1 {
    font-size: 48px;
    font-weight: bold;
    color: #38bdf8;
    text-align: center;
}

/* Subheaders */
h2, h3 {
    color: #22c55e;
}

/* Metric Cards */
div[data-testid="metric-container"] {
    background-color: #111827;
    border: 1px solid #1f2937;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
}

/* File uploader box */
section[data-testid="stFileUploader"] {
    background-color: #020617;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 15px;
}

/* Dataframe style */
div[data-testid="stDataFrame"] {
    background-color: #020617;
    border-radius: 10px;
}

/* Buttons */
button {
    background-color: #22c55e !important;
    color: white !important;
    border-radius: 8px !important;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ===============================
# DARK THEME BACKGROUND
# ===============================

st.markdown("""
<style>
body {
    background-color: #0E1117;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ===============================
# HEADER
# ===============================

st.title("📊 AI YouTube Channel Analytics Dashboard")
st.write("Upload a YouTube Analytics CSV file to analyze channel performance and growth insights.")

# ===============================
# FILE UPLOADER
# ===============================

uploaded_file = st.file_uploader("Upload YouTube Analytics CSV", type=["csv"])

# ===============================
# MAIN EXECUTION BLOCK
# ===============================

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # ===============================
    # DATASET PREVIEW
    # ===============================

    st.subheader("📂 Dataset Preview")
    st.dataframe(df.head())

    # ===============================
    # CHANNEL PERFORMANCE METRICS
    # ===============================

    st.subheader("📈 Channel Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    total_views = df["views"].sum() if "views" in df.columns else 0
    total_likes = df["likes"].sum() if "likes" in df.columns else 0
    total_comments = df["comments"].sum() if "comments" in df.columns else 0
    total_watch_time = df["watch_time_(hours)"].sum() if "watch_time_(hours)" in df.columns else 0

    col1.metric("Total Views", f"{total_views:,}")
    col2.metric("Total Likes", f"{total_likes:,}")
    col3.metric("Total Comments", f"{total_comments:,}")
    col4.metric("Total Watch Time (hrs)", f"{round(total_watch_time,2)}")

    # ===============================
    # AI SUBSCRIBER GROWTH PREDICTION
    # ===============================

    st.subheader("🤖 AI Subscriber Growth Prediction")

    predicted_growth = 0

    if "views" in df.columns and "likes" in df.columns:
        predicted_growth = (df["views"].mean() * 0.02) + (df["likes"].mean() * 0.5)

    st.metric("Predicted Subscriber Growth", int(predicted_growth))

    if predicted_growth > 100:
        st.success("📈 Channel is predicted to grow strongly.")
    else:
        st.warning("⚠ Channel growth may be moderate.")

    # ===============================
    # DETECT VIDEO TITLE COLUMN
    # ===============================

    title_column = None

    for col in df.columns:
        if "title" in col:
            title_column = col

    # ===============================
    # TOP PERFORMING VIDEOS
    # ===============================

    if title_column and "views" in df.columns:

        st.subheader("🏆 Top Performing Videos")

        top_videos = df.sort_values(by="views", ascending=False).head(5)

        st.dataframe(top_videos[[title_column, "views"]])

    # ===============================
    # ANALYTICS CHARTS
    # ===============================

    st.subheader("📊 Analytics Charts")

    # Views Chart
    if "views" in df.columns:
        st.write("### Views Distribution")
        st.bar_chart(df["views"])

    # Likes Chart
    if "likes" in df.columns:
        st.write("### Likes Distribution")
        st.bar_chart(df["likes"])

    # Comments Chart
    if "comments" in df.columns:
        st.write("### Comments Distribution")
        st.bar_chart(df["comments"])

    # Watch Time Chart
    if "watch_time_(hours)" in df.columns:
        st.write("### Watch Time Distribution")
        st.line_chart(df["watch_time_(hours)"])

    # ===============================
    # INSIGHTS
    # ===============================

    st.subheader("🔍 Channel Insights")

    if total_views > 1000000:
        st.success("Your channel has strong viewer engagement.")

    if total_likes > total_views * 0.05:
        st.info("Your audience shows high engagement through likes.")

    if total_comments > 0:
        st.info("Audience interaction through comments is active.")

    # ===============================
    # STRATEGY RECOMMENDATIONS
    # ===============================

    st.subheader("🚀 Strategy Recommendations")

    st.write("• Upload consistently to maintain audience engagement.")
    st.write("• Focus on videos similar to top-performing content.")
    st.write("• Improve thumbnails to increase click-through rate.")
    st.write("• Encourage viewers to like and comment.")

    # ===============================
    # FOOTER
    # ===============================

    st.markdown("---")
    st.write("AI YouTube Analytics Dashboard | Final Year Project")

else:

    st.info("Please upload a YouTube Analytics CSV file to begin analysis.")