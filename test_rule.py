import pandas as pd

df = pd.read_csv("fraudTest.csv",
                 usecols=["trans_date_trans_time", "amt", "is_fraud"],
                 parse_dates=["trans_date_trans_time"])

hour = df["trans_date_trans_time"].dt.hour
flag = ((hour >= 22) | (hour < 4)) & (df["amt"] > 250)
caught = df.loc[flag, "is_fraud"].sum()

print("alerts:", flag.sum())
print("fraud caught %:", round(caught / df["is_fraud"].sum() * 100, 2))
print("alerts that are fraud %:", round(caught / flag.sum() * 100, 2))