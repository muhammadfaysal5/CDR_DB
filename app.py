import streamlit as st
import pandas as pd
import plotly.express as px
from utils import clean_data

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="CDR Investigation Dashboard",
    layout="wide"
)

# -------------------- HIDE STREAMLIT BRANDING --------------------
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------- CUSTOM HEADER --------------------
st.markdown("""
<style>
.big-title {
    font-size: 36px;
    font-weight: 700;
}
.sub-title {
    font-size: 16px;
    color: #9BA4B5;
}
.section-title {
    font-size: 22px;
    font-weight: 600;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">📞 CDR Investigation Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Telecommunication Intelligence & Pattern Analysis</div>', unsafe_allow_html=True)
st.markdown("---")

# -------------------- FILE UPLOAD --------------------
st.subheader("📂 Upload Telecommunication Data")
st.caption("Supported formats: CSV, XLS, XLSX")

uploaded_file = st.file_uploader(
    "",
    type=["csv", "xls", "xlsx"]
)

# -------------------- PROCESS FILE --------------------
if uploaded_file:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        df = clean_data(df)

        st.success("✅ File uploaded and processed successfully")

        # -------------------- KPI METRICS --------------------
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Records", len(df))
        col2.metric("Unique Callers", df["a_party"].nunique() if "a_party" in df else "N/A")
        col3.metric("Unique Contacts", df["b_party"].nunique() if "b_party" in df else "N/A")
        col4.metric(
            "Total Call Duration",
            int(df["duration"].sum()) if "duration" in df else "N/A"
        )

        # -------------------- DATA PREVIEW --------------------
        st.markdown('<div class="section-title">📄 Data Preview</div>', unsafe_allow_html=True)
        st.dataframe(df.head(20), use_container_width=True)

        # -------------------- TIMELINE ANALYSIS --------------------
        if "timestamp" in df.columns:
            st.markdown('<div class="section-title">⏱ Timeline Analysis</div>', unsafe_allow_html=True)
            st.caption("Identify peak communication hours and unusual activity")

            timeline = (
                df.dropna(subset=["timestamp"])
                .groupby(df["timestamp"].dt.hour)
                .size()
                .reset_index(name="count")
            )

            fig = px.bar(
                timeline,
                x="timestamp",
                y="count",
                title="Hourly Communication Pattern",
                template="plotly_dark"
            )

            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

        # -------------------- NETWORK ANALYSIS --------------------
        if "b_party" in df.columns:
            st.markdown('<div class="section-title">📞 Network Intelligence</div>', unsafe_allow_html=True)
            st.caption("Most frequently contacted numbers")

            contacts = (
                df["b_party"]
                .value_counts()
                .head(10)
                .reset_index()
            )
            contacts.columns = ["Contact", "Frequency"]

            fig = px.bar(
                contacts,
                x="Contact",
                y="Frequency",
                title="Top 10 Contacts",
                template="plotly_dark"
            )

            st.plotly_chart(fig, use_container_width=True)

        # -------------------- ANOMALY DETECTION --------------------
        if "duration" in df.columns:
            st.markdown('<div class="section-title">🚨 Anomaly Detection</div>', unsafe_allow_html=True)
            st.caption("Automatically detected unusually long calls")

            threshold = df["duration"].quantile(0.95)
            outliers = df[df["duration"] > threshold]

            st.dataframe(outliers, use_container_width=True)

    except Exception as e:
        st.error(f"❌ Error processing file: {e}")
