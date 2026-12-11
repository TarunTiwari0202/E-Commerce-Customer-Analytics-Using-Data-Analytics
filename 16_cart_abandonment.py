import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

abandoned = df["cart_abandoned"].sum()

total = len(df)

rate = (abandoned / total) * 100

print("Cart Abandonment Rate:", round(rate,2), "%")