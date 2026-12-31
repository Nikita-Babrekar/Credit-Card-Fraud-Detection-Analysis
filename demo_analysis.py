import pandas as pd

df = pd.read_csv("fraudTrain.csv",
                 usecols=["trans_date_trans_time", "dob", "gender",
                          "state", "is_fraud"],
                 parse_dates=["trans_date_trans_time", "dob"])

age = (df["trans_date_trans_time"] - df["dob"]).dt.days // 365
df["age_group"] = pd.cut(age, bins=[0, 25, 35, 50, 65, 120],
                         labels=["up to 25", "26-35", "36-50",
                                 "51-65", "65+"])

for col in ["age_group", "gender", "state"]:
    result = df.groupby(col, observed=True)["is_fraud"].agg(["count", "mean"])
    result["mean"] = (result["mean"] * 100).round(2)
    print(result.sort_values("mean", ascending=False).head(10))