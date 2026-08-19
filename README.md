# Digital Forensic Timeline Reconstruction & Attack Detection Tool

## CIAP Activity – Digital Forensics

### Team
- Sunali
- Priya Gaglani

## Objective
This Python/Streamlit tool analyzes simulated forensic CSV logs, reconstructs events chronologically, and detects suspicious patterns using transparent rule-based techniques.

## Important academic note
The dataset is **simulated and Yahoo-breach-inspired** for demonstration. It is not Yahoo's confidential/internal forensic data and must not be presented as such.

## Detection rules
1. Brute force: >= 3 failed logins from the same IP.
2. Suspicious login: successful login after repeated failed attempts.
3. Possible data exfiltration: DATA_EXPORT >= 500 MB.
4. Suspicious database access after repeated failed logins.

## Run
Open terminal in this folder:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then upload either:
- dataset/normal_logs.csv
- dataset/attack_logs.csv

## CIAP rubric mapping
Relevance: digital evidence and incident timeline reconstruction.
Tool/Method: Python, Pandas, Streamlit, rule-based forensic detection.
Implementation: working dashboard and downloadable report.
Validation: normal and attack datasets with expected detection outcomes.
Presentation: divide explanation between both team members.
