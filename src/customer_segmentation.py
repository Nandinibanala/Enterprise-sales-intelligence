import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "processed" / "cleaned_superstore.csv"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

snapshot_date = df["Order Date"].max() + pd.Timedelta(days=1)

rfm = df.groupby("Customer ID").agg(
    Recency=("Order Date", lambda x: (snapshot_date - x.max()).days),
    Frequency=("Order ID", "nunique"),
    Monetary=("Sales", "sum")
)

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"), 4, labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]
)

rfm["Segment"] = rfm["RFM_Score"].apply(
    lambda score:
    "Champions" if score >= 10 else
    "Loyal Customers" if score >= 8 else
    "Potential Loyalists" if score >= 6 else
    "At Risk"
)

output_path = BASE_DIR / "data" / "processed" / "customer_segments.csv"

rfm.to_csv(output_path)

print(rfm.head(10))
print("\nCustomer Segment Counts:")
print(rfm["Segment"].value_counts())
print("\nSaved:", output_path)