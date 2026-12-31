import pandas as pd

df = pd.read_csv("fraudTrain.csv",
                 usecols=["trans_date_trans_time", "amt", "category",
                          "gender", "state", "is_fraud"],
                 parse_dates=["trans_date_trans_time"])

df["hour"] = df["trans_date_trans_time"].dt.hour
night = (df["hour"] >= 22) | (df["hour"] < 4)
df["alert"] = (night & (df["amt"] > 250)).astype(int)

df.to_csv("fraud_dashboard.csv", index=False)
print("Saved rows:", len(df))