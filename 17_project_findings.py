import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

print("="*60)
print("PROJECT FINDINGS")
print("="*60)

print("\nTotal Revenue")
print(round(df["revenue"].sum(),2))

print("\nTotal Customers")
print(df["customer_id"].nunique())

print("\nAverage Rating")
print(round(df["rating"].mean(),2))

print("\nCart Abandonment")
print(round((df["cart_abandoned"].sum()/len(df))*100,2),"%")

print("\nTop Product Categories")

print(
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)