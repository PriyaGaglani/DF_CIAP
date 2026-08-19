import pandas as pd

def detect_threats(df):
    threats = []
    failed = df[df["event"].eq("LOGIN_FAILED")]
    if not failed.empty:
        counts = failed.groupby("ip").size()
        for ip, n in counts.items():
            if n >= 3:
                threats.append(f"Brute Force detected: {n} failed login attempts from IP {ip}")

    successful = df[df["event"].eq("LOGIN")]
    for _, row in successful.iterrows():
        prior_failures = failed[
            (failed["ip"] == row["ip"]) &
            (failed["timestamp"] < row["timestamp"])
        ]
        if len(prior_failures) >= 3:
            threats.append(
                f"Suspicious Login: successful login from {row['ip']} after {len(prior_failures)} failed attempts"
            )

    exports = df[(df["event"] == "DATA_EXPORT") & (df["data_size"] >= 500)]
    for _, row in exports.iterrows():
        threats.append(
            f"Possible Data Exfiltration: {row['data_size']} MB exported by {row['user']} from {row['ip']}"
        )

    db = df[df["event"] == "DB_ACCESS"]
    for _, row in db.iterrows():
        prior = failed[
            (failed["ip"] == row["ip"]) &
            (failed["timestamp"] < row["timestamp"])
        ]
        if len(prior) >= 3:
            threats.append(
                f"Suspicious Database Access: {row['user']} accessed database after repeated failed logins"
            )
    return list(dict.fromkeys(threats))
