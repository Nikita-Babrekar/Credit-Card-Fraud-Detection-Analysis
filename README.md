# Credit Card Fraud Detection Analysis

Rule-based analysis of card transactions to find fraud patterns and suggest real-time alert triggers. No machine learning is used.

**Tools:** Python, Pandas, Matplotlib, Power BI

## Business Question

Which transaction patterns consistently signal fraudulent behaviour, and what triggers should be set in a real-time fraud alert system?

## Dataset

[Credit Card Transactions Fraud Detection Dataset](https://www.kaggle.com/datasets/kartik2112/fraud-detection) (Kaggle). The data is **simulated** using the Sparkov generator.

- `fraudTrain.csv`: 1,296,675 transactions, 7,506 fraud (0.58%). Used to find patterns and design the rule.
- `fraudTest.csv`: used to test the rule on transactions not used to design it.

## Dashboard

![Power BI dashboard](credit_card_fraud.png)

## Key Findings

- **Time:** fraud rates are about 2.8 to 2.9% from 10 PM to midnight and 1.4 to 1.5% from midnight to 4 AM, against about 0.1% for the rest of the day.
- **Amount:** transactions above $250 are about 3% of all transactions but about 75% of fraud cases.
- **Category:** `shopping_net`, `misc_net` and `grocery_pos` have the highest fraud rates.
- **Demographics:** age and gender show much smaller differences than time and amount, so they are not used in the alert rule.

## Alert Rule

Flag a transaction if it is **between 10 PM and 4 AM** and **above $250**.

| Measure | Train | Test |
|---|---|---|
| Fraud caught | 63.44% | 62.61% |
| Alerts that are fraud | 39.44% | 30.12% |

**Recommendation:** ask for extra verification, such as an OTP, when the rule fires. Monitor, rather than block, daytime transactions above $250.

## Limitations

- The data is simulated, so the findings do not describe real-world fraud.
- The rule misses more than a third of fraud cases.
- About 70% of alerts on the test data are genuine transactions.
- Small groups, such as Delaware with 9 transactions, are not reliable.
