import pandas as pd
import matplotlib.pyplot as plt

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

segment_counts = segments.value_counts()

plt.figure(figsize=(8,5))
segment_counts.plot(kind="bar")

plt.title("Customer Segmentation")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()