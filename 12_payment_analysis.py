import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

payment_revenue = (
    df.groupby("payment_method")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Payment Method\n")
print(payment_revenue)