import pandas as pd

# Load dataset
df = pd.read_csv("data/Ecommerce.csv")

# Basic Information
print("Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())