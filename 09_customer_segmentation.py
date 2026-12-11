import pandas as pd

print("Loading dataset...")

df = pd.read_csv("data/Ecommerce.csv")

print("Dataset loaded!")

print("Rows:", len(df))

print("Unique customers:")

print(df["customer_id"].nunique())

customer_revenue = df.groupby("customer_id")["revenue"].sum()

print("\nTop 10 Customers")

print(customer_revenue.nlargest(10))