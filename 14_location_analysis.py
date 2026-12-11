import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

location_revenue = (
    df.groupby("location")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(location_revenue.head(10))