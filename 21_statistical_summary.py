import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

print("Revenue Statistical Summary")
print(df["revenue"].describe())