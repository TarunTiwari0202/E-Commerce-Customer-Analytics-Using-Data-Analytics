import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

print("\nAverage Customer Rating")

print(round(df["rating"].mean(), 2))