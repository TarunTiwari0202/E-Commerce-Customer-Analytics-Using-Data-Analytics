import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

print("="*50)

print("TOTAL RECORDS")
print(len(df))

print("="*50)

print("TOTAL CUSTOMERS")
print(df["customer_id"].nunique())

print("="*50)

print("TOTAL REVENUE")
print(round(df["revenue"].sum(),2))

print("="*50)

print("AVERAGE REVENUE")
print(round(df["revenue"].mean(),2))

print("="*50)

print("PURCHASED SESSIONS")
print(df["purchased"].sum())

print("="*50)

print("CART ABANDONED")
print(df["cart_abandoned"].sum())