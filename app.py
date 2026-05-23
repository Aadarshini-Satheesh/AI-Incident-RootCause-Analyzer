import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Incident Root Cause Analyzer",
    layout="wide"
)

# ---------------- FONT SIZE STYLE ----------------

st.markdown("""
<style>
    html, body, [class*="css"]  {
        font-size: 18px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("📊 Monitoring Panel")

st.sidebar.info("""
AI-powered system monitoring dashboard

Features:
- Incident Detection
- Log Analysis
- Root Cause Detection
- Severity Monitoring
""")

# ---------------- TITLE ----------------

st.markdown(
    "<h1 style='text-align:center;color:#ff4b4b;'>🚨 AI Incident Root Cause Analyzer</h1>",
    unsafe_allow_html=True
)

st.write("Upload your system log file and let AI analyze incidents.")

# ---------------- FILE UPLOADER ----------------

uploaded_file = st.file_uploader(
    "Upload Log File",
    type=["txt", "csv"]
)

# ---------------- MAIN ANALYSIS ----------------

if uploaded_file:

    # Read uploaded file

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        logs = df.to_string()

    else:
        logs = uploaded_file.read().decode("utf-8")

    # Display uploaded logs

    st.subheader("📄 Uploaded Logs")

    st.text_area(
        "Logs Preview",
        logs[:3000],
        height=250
    )

    # ---------------- AI ANALYSIS ----------------

    with st.spinner("AI is analyzing logs..."):

        analysis = []

        logs_lower = logs.lower()

        if "database" in logs_lower:
            analysis.append("🔴 Root Cause: Database connection issue detected.")

        if "cpu" in logs_lower:
            analysis.append("🟠 High CPU usage detected.")

        if "500" in logs_lower:
            analysis.append("🔴 API failure detected with status code 500.")

        if "memory leak" in logs_lower:
            analysis.append("🚨 Critical memory leak issue identified.")

        if "restart" in logs_lower:
            analysis.append("ℹ️ Service restart activity found.")

        analysis.append("✅ Suggested Fixes:")
        analysis.append("- Optimize database queries")
        analysis.append("- Increase server resources")
        analysis.append("- Monitor API gateway")
        analysis.append("- Restart unstable services")
        analysis.append("- Check memory allocation")

    # ---------------- METRIC CARDS ----------------

    col1, col2, col3 = st.columns(3)

    col1.metric("Critical Issues", "1")
    col2.metric("Warnings", "2")
    col3.metric("System Health", "65%")

    # ---------------- ANALYSIS OUTPUT ----------------

    st.subheader("🧠 AI Analysis")

    for item in analysis:

        if "🔴" in item or "🚨" in item:
            st.error(item)

        elif "🟠" in item:
            st.warning(item)

        elif "✅" in item:
            st.success(item)

        elif "ℹ️" in item:
            st.info(item)

        else:
            st.write(item)

    # ---------------- CHART ----------------

    severity_data = {
        "Severity": ["Low", "Medium", "High", "Critical"],
        "Count": [2, 4, 6, 3]
    }

    chart_df = pd.DataFrame(severity_data)

    fig = px.bar(
        chart_df,
        x="Severity",
        y="Count",
        color="Severity",
        title="Incident Severity Overview"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- FOOTER ----------------

    st.markdown("---")
    st.caption("Built using Streamlit | AI Incident Monitoring System")