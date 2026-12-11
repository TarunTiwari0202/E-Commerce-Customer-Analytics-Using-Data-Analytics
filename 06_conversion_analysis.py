import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

total_sessions = len(df)

purchases = df["purchased"].sum()

conversion_rate = (purchases / total_sessions) * 100

print("Total Sessions:", total_sessions)
print("Purchases:", purchases)
print("Conversion Rate:", round(conversion_rate,2), "%")