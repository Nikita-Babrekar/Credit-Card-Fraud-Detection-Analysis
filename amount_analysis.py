import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("fraudTrain.csv", usecols=["amt", "is_fraud"])

labels = ["0-50", "50-100", "100-250", "250-500", "500-1000", "1000+"]
df["amount_range"] = pd.cut(df["amt"], labels=labels,
                            bins=[0, 50, 100, 250, 500, 1000, float("inf")])

result = df.groupby("amount_range", observed=False)["is_fraud"].agg(
    ["count", "sum", "mean"])
result["mean"] = (result["mean"] * 100).round(2)
result.columns = ["transactions", "frauds", "fraud_rate_pct"]
print(result)

result["fraud_rate_pct"].plot(kind="bar", title="Fraud rate (%) by amount")
plt.tight_layout()
plt.savefig("amount_patterns.png")
plt.show()