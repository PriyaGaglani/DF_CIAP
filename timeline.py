import pandas as pd

def build_timeline(df):
    t = df.sort_values("timestamp").copy()
    cols = ["timestamp","user","ip","event","data_size","suspicious","reason"]
    return t[cols].reset_index(drop=True)
