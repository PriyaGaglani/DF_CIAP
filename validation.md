# Result & Validation

## Test 1 – Normal dataset
Input: `normal_logs.csv`

Expected:
- No brute force
- No suspicious login
- No large data export
- Suspicious events = 0

Expected status: PASS

## Test 2 – Attack dataset
Input: `attack_logs.csv`

Expected:
- Brute force detected from `45.23.11.9`
- Suspicious login detected
- Suspicious database access detected
- Possible data exfiltration detected
- Suspicious events > 0

Expected status: PASS

## Demo sequence
1. Run Streamlit.
2. Upload normal_logs.csv and show zero alerts.
3. Upload attack_logs.csv.
4. Show threat cards and reconstructed timeline.
5. Download forensic_report.txt.
6. Explain that the records are simulated for educational validation.
