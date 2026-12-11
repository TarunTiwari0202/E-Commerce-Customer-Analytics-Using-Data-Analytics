import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

category_sales = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)