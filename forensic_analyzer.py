import pandas as pd

def analyze_logs(df):
    required = {"timestamp","user","ip","event","data_size"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))

    out = df.copy()
    out["timestamp"] = pd.to_datetime(out["timestamp"], errors="coerce")
    out["data_size"] = pd.to_numeric(out["data_size"], errors="coerce").fillna(0)
    out = out.dropna(subset=["timestamp"]).sort_values("timestamp").reset_index(drop=True)

    out["suspicious"] = False
    out["reason"] = ""

    failed = out["event"].eq("LOGIN_FAILED")
    failed_counts = out.loc[failed].groupby("ip").size()

    for ip, count in failed_counts.items():
        if count >= 3:
            idx = out.index[(out["ip"] == ip) & failed]
            out.loc[idx, "suspicious"] = True
            out.loc[idx, "reason"] = "Brute-force pattern"

    for i, row in out.iterrows():
        if row["event"] == "LOGIN":
            prior = out[(out["ip"] == row["ip"]) &
                        (out["event"] == "LOGIN_FAILED") &
                        (out["timestamp"] < row["timestamp"])]
            if len(prior) >= 3:
                out.loc[i, "suspicious"] = True
                out.loc[i, "reason"] = "Login after repeated failures"




































                

        if row["event"] == "DATA_EXPORT" and row["data_size"] >= 500:
            out.loc[i, "suspicious"] = True
            out.loc[i, "reason"] = "Large data export"

    return out
