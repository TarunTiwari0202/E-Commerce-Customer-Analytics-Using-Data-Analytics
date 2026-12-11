import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Ecommerce.csv")

category_sales = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,5))
category_sales.plot(kind="bar")

plt.title("Revenue by Product Category")
plt.ylabel("Revenue")

plt.tight_layout()

plt.show()