
# ISM2411 Lab 14: Clean a Messy Sales CSV
# Name: Logan Munn

# Reflection Questions:
# 1. The most ambiguous decision is whether to drop, fill, or flag missing values. I would want to know why the data is missing and whether another reliable source could provide the correct information.
# 2. My comments explain why I made each cleaning decision. Missing order. IDs and dates are dropped because they are necessary to identify orders. Missing quantities are filled with the mean to preserve those rows. Negative revenue is kept because it represents customer returns.
# 3. One unexpected finding was the quantity of 9,999. This is much higher than normal quantities and is identified as a placeholder, not a real order. I also noticed negative revenues, which represent returns.

import pandas as pd

# EXERCISE 1: INSPECT

df = pd.read_csv("data/messy_sales.csv")

print("EXERCISE 1: INSPECT")
print(df.info())
print(df.isnull().sum())

# Data quality issues:
# - Order ID has 31 missing values.
# - Order Date has 25 missing values.
# - Region has 111 missing values.
# - Quantity Sold has 94 missing values.
# - Customer ID has 362 missing values.
# - Order Date is stored as an object instead of datetime.
# - Unit Price is stored as an object instead of float.

# EXERCISE 2: STANDARDIZE COLUMN NAMES

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("EXERCISE 2: COLUMN NAMES")
print(df.columns.tolist())

# EXERCISE 3: HANDLE MISSING VALUES

print("EXERCISE 3: MISSING VALUES")
print("Shape before cleaning:", df.shape)

# Drop rows missing order IDs or dates because these are
# essential for identifying and tracking sales.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities with the mean because quantity is
# numeric and filling preserves rows that would otherwise be lost.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())

# EXERCISE 4: FIX DATA TYPES

print("EXERCISE 4: FIX TYPES")

# Convert order dates to datetime.
# Invalid dates become NaT.
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Dates converted to NaT:", df["order_date"].isna().sum())

# Remove dollar signs and commas before converting prices.
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Convert quantity sold to integers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each sale.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# EXERCISE 5: CHECK DUPLICATES

print("\nEXERCISE 5: DUPLICATES")

print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows so sales are not counted twice.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# EXERCISE 6: DESCRIBE

print("\nEXERCISE 6: DESCRIPTIVE STATISTICS")

print(df.describe())

# The maximum quantity of 9,999 is suspicious because it is
# much higher than the median quantity. The assignment identifies
# this as a placeholder, so those rows are removed.
# Negative revenue is kept because it represents customer returns.
# The mean revenue is higher than the median, possibly because
# expensive orders increase the average.
# The maximum unit price is also much higher than the median.
# This could represent expensive products and should be investigated.

print("Rows with quantity 9,999:",
      (df["quantity_sold"] == 9999).sum())

# Remove the placeholder quantities because they are not real orders.
# Keep negative revenues because they represent returns.
df = df[df["quantity_sold"] != 9999]

print("Shape after removing placeholder quantities:", df.shape)

# EXERCISE 7: SAVE

print("EXERCISE 7: SAVE CLEANED DATA")

# Save the cleaned data without the pandas index.
df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV without parsing dates.
reloaded = pd.read_csv("data/clean_sales.csv")

print("\nInfo without parse_dates:")
print(reloaded.info())

# Reload the CSV with order_date parsed as datetime.
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("Info with parse_dates:")
print(reloaded.info())

print("Final cleaned shape:", reloaded.shape)
print("Cleaned data saved successfully!")
