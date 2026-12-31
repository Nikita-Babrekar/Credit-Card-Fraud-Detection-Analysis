import pandas as pd

df = pd.read_csv("fraudTrain.csv")
print(df.shape)
print(df["is_fraud"].value_counts())
print("Fraud rate %:", round(df["is_fraud"].mean() * 100, 2))