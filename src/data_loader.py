
import pandas as pd
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
DATA_PATH = BASE_DIR / "data" / "raw" / "Sample - Superstore.csv"

# Load dataset
df = pd.read_csv(DATA_PATH, encoding="latin1")

# Convert date columns into proper datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)
df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)

# Calculate shipping duration in days
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Display first 5 rows
print(df.head())

# Display dataset information
print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# Check dataset information
print("\n--- DATASET INFORMATION ---")
df.info()

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# Display shipping duration
print("\n--- SHIPPING DURATION ---")
print(df[["Order Date", "Ship Date", "Shipping Days"]].head())

# Calculate average shipping days
print("\nAverage Shipping Days:", df["Shipping Days"].mean())

# BUSINESS KPI ANALYSIS

print("\n========== BUSINESS KPIs ==========")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Customers: {total_customers}")
print(f"Total Quantity Sold: {total_quantity}")
print(f"Profit Margin: {profit_margin:.2f}%")
# Save processed dataset
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "cleaned_superstore.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", OUTPUT_PATH)