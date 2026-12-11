import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

device_revenue = (
    df.groupby("device_type")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(device_revenue)