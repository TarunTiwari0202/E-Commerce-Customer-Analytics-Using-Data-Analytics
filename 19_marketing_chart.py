import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Ecommerce.csv")

channel_revenue = (
    df.groupby("marketing_channel")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))

channel_revenue.plot(kind="bar")

plt.title("Revenue by Marketing Channel")

plt.ylabel("Revenue")

plt.tight_layout()

plt.show()