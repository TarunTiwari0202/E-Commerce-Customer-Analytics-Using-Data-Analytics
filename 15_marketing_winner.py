import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

channel_revenue = (
    df.groupby("marketing_channel")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(channel_revenue)