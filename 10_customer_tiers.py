import pandas as pd

df = pd.read_csv("data/Ecommerce.csv")

customer_revenue = (
    df.groupby("customer_id")["revenue"]
    .sum()
)

def customer_tier(revenue):

    if revenue >= 3000:
        return "VIP"

    elif revenue >= 1500:
        return "Loyal"

    elif revenue >= 500:
        return "Regular"

    else:
        return "Low Value"

segments = customer_revenue.apply(customer_tier)

print("\nCustomer Segments\n")
print(segments.value_counts())