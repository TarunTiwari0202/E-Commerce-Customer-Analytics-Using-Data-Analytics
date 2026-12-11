import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Ecommerce.csv")

location_revenue = (
    df.groupby("location")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))

location_revenue.plot(kind="bar")

plt.title("Top 10 Locations by Revenue")

plt.ylabel("Revenue")

plt.tight_layout()

plt.show()