# Short Technical Report

## Title
Digital Forensic Timeline Reconstruction and Attack Detection Tool

## 1. Introduction
Digital forensic investigation requires investigators to collect, preserve, examine and interpret digital evidence. Logs are valuable artifacts because they record timestamped activities. This project develops a small practical tool for reconstructing such events into a forensic timeline and identifying suspicious patterns.

## 2. Problem Statement
Manual examination of large numbers of log entries is time-consuming. The project addresses this problem by automatically sorting events, applying transparent detection rules and presenting suspicious events.

## 3. Forensic Relevance
The project is relevant to incident investigation because it uses digital artifacts including timestamps, users, IP addresses, authentication events, database access and data-export records.

## 4. Method
The system reads a CSV file, validates columns, converts timestamps, sorts events chronologically, detects suspicious patterns and displays the results through a Streamlit dashboard.

## 5. Detection
Brute force is detected when three or more failed logins originate from one IP. A successful login following repeated failures is flagged as suspicious. A data export of at least 500 MB is flagged as possible data exfiltration.

## 6. Implementation
Python is used for the analysis logic, Pandas for tabular processing, Matplotlib for visualization and Streamlit for the user interface.

## 7. Validation
A normal dataset is expected to generate zero suspicious events. An attack dataset contains repeated failed logins, a successful login, database access and a large data export. The expected detections demonstrate that the rules operate correctly.

## 8. Yahoo Case Study Connection
The project can be presented alongside the Yahoo data-breach research as a practical demonstration of timeline reconstruction. The Yahoo connection is a case-study motivation; the uploaded logs are simulated and are not claimed to be Yahoo's internal evidence.

## 9. Limitations
Rule-based detection is intentionally simple and can produce false positives or miss sophisticated attacks. The tool is an educational prototype and not a replacement for a professional SIEM or forensic suite.

## 10. Future Scope
Future versions can include graph-based Chain of Artifacts visualization, machine learning, additional artifact types, automatic PDF reporting and explainable anomaly detection.

## 11. Conclusion
The project demonstrates a complete mini forensic workflow from evidence input to timeline reconstruction, suspicious-event detection, visualization and report generation.
