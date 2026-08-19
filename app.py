import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from forensic_analyzer import analyze_logs
from timeline import build_timeline
from detector import detect_threats

st.set_page_config(page_title="Digital Forensic Analyzer", page_icon="🔎", layout="wide")

st.title("🔎 Digital Forensic Timeline Reconstruction & Attack Detection Tool")
st.caption("CIAP Activity – Digital Forensics | Yahoo-breach-inspired simulated forensic logs")

uploaded = st.file_uploader("Upload forensic CSV log", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
    st.subheader("📁 Uploaded Evidence")
    st.dataframe(df, use_container_width=True)

    analyzed = analyze_logs(df)
    threats = detect_threats(analyzed)
    timeline = build_timeline(analyzed)

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Events", len(analyzed))
    c2.metric("Suspicious Events", int(analyzed["suspicious"].sum()))
    c3.metric("Threat Types", len(threats))
    c4.metric("Unique IPs", analyzed["ip"].nunique())

    st.subheader("🚨 Threat Detection")
    if threats:
        for t in threats:
            st.error(t)
    else:
        st.success("No rule-based threats detected.")

    st.subheader("🕒 Reconstructed Timeline")
    st.dataframe(timeline, use_container_width=True)

    st.subheader("📊 Event Distribution")
    counts = analyzed["event"].value_counts()
    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax)
    ax.set_xlabel("Event")
    ax.set_ylabel("Count")
    ax.set_title("Forensic Event Distribution")
    plt.xticks(rotation=30, ha="right")
    st.pyplot(fig)

    st.subheader("⚠️ Suspicious Events")
    suspicious = analyzed[analyzed["suspicious"]]
    st.dataframe(suspicious, use_container_width=True)

    report = []
    report.append("DIGITAL FORENSIC INVESTIGATION REPORT")
    report.append("="*45)
    report.append(f"Total events: {len(analyzed)}")
    report.append(f"Suspicious events: {int(analyzed['suspicious'].sum())}")
    report.append("")
    report.append("THREATS:")
    report.extend("- " + t for t in threats)
    report.append("")
    report.append("RECONSTRUCTED TIMELINE:")
    report.append(timeline.to_string(index=False))

    st.download_button(
        "📄 Download Forensic Report",
        "\n".join(report),
        file_name="forensic_report.txt",
        mime="text/plain"
    )
else:
    st.info("Upload normal_logs.csv or attack_logs.csv from the dataset folder to start the investigation.")
    st.markdown("""
    ### Detection Rules
    - **Brute Force:** 3 or more failed logins from the same IP.
    - **Suspicious Login:** successful login after repeated failures.
    - **Possible Data Exfiltration:** DATA_EXPORT with data size >= 500 MB.
    - **Suspicious DB Access:** DB_ACCESS following suspicious authentication.
    """)
