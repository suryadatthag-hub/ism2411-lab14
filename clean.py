# Self Assessment
#
# 1. The filling is the most difficult area for me. I would investigate
#    why some values are missing and if there are any standard amounts
#    that vary across product types.
#
# 2. Yes. I described the importance of order ID and date not being
#    missing. I also described why missing quantity values were filled
#    and why returns were retained but the missing values were deleted.
#
# 3. I was unaware that the max quantity was 9,999. A missing value
#    such as this can significantly distort the total revenue value.

import pandas as pd

# Exercise 1
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Order ID is missing in 31 rows, and Order Date is missing in 25 rows.
# Quantity Sold is missing in 94 rows, and Customer ID is missing in 362.
# Unit Price is stored as text but needs to be a float for calculations.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3
print("Shape before dropping missing IDs and dates:", df.shape)
# Orders need an ID and date to be tracked. Missing customer IDs can stay
# because those orders still count toward sales.
df = df.dropna(subset=["order_id", "order_date"])
print("Shape after dropping missing IDs and dates:", df.shape)

# Only a small share of quantities are missing, so the mean gives an
# estimate for those rows while keeping their other sales information.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

# Exercise 4
# Remove currency formatting so prices can be used in calculations.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
# Coerce dates that fail the default parser so they can be counted.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates converted to NaT:", df["order_date"].isnull().sum())
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# Exercise 5
duplicates = df.duplicated().sum()
print("Duplicate rows:", duplicates)
if duplicates > 0:
    # Repeated export rows would count the same sale twice.
    df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())
# The maximum quantity of 9,999 is a data entry placeholder. Remove those
# rows because including them would inflate total sales and revenue.
# The negative minimum revenue comes from returns. Keep those rows
# because the money was refunded and should reduce net sales.
df = df[df["quantity_sold"] != 9999]

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)
saved = pd.read_csv("data/clean_sales.csv")
saved.info()
saved = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
saved.info()
