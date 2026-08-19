# CIAP Presentation – Slide Content

## Slide 1 – Title
Digital Forensic Timeline Reconstruction and Attack Detection Tool

Course: Digital Forensics  
Members: Sunali, Priya Gaglani

## Slide 2 – Problem
Large forensic logs contain many events. Investigators need to identify suspicious activity and reconstruct the sequence of events.

## Slide 3 – Forensic Relevance
Logs provide digital evidence such as timestamps, users, IP addresses and activity records. Timeline reconstruction helps investigators understand incident progression.

## Slide 4 – Proposed Solution
Upload CSV → preprocess → detect threats → correlate events → reconstruct timeline → generate report.

## Slide 5 – Technologies
Python, Pandas, Streamlit, Matplotlib, CSV.

## Slide 6 – Detection Rules
Brute force, suspicious login, suspicious database access, possible data exfiltration.

## Slide 7 – Demo
First upload normal_logs.csv. Then upload attack_logs.csv.

## Slide 8 – Validation
Compare expected and actual results. Show PASS for each test case.

## Slide 9 – Yahoo Case Study Connection
The tool is inspired by the forensic need to reconstruct a large-scale historical breach. It does not use Yahoo's confidential logs.

## Slide 10 – Conclusion
The tool demonstrates how structured forensic logs can be converted into a chronological timeline and analyzed for suspicious patterns.
