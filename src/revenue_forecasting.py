import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "processed" / "cleaned_superstore.csv"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly["Month_Number"] = np.arange(len(monthly))

X = monthly[["Month_Number"]]
y = monthly["Sales"]

model = LinearRegression()
model.fit(X, y)

future = pd.DataFrame({
    "Month_Number": range(len(monthly), len(monthly) + 6)
})

future["Forecasted_Revenue"] = model.predict(future)

future["Forecasted_Revenue"] = future[
    "Forecasted_Revenue"
].clip(lower=0)

print("\nNEXT 6 MONTHS REVENUE FORECAST")
print(future.round(2))

future.to_csv(
    BASE_DIR / "data" / "processed" / "revenue_forecast.csv",
    index=False
)

print("\nForecast saved successfully!")