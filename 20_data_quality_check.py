import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

print("Missing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())