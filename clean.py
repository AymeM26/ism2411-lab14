import pandas as pd

print("---Exercise 1: Inspect---")
df=pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Data quality issues observed:
# 1. (fill in after running)
# 2. (fill in after running)
# 3. (fill in after running)

print("---Exercise 2: Standarize column names---")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(list(df.columns))

print("---Exercise 3: Handling missing values---")
print("Shape before:", df.shape)

# DROP rows missing order_id or order_date: without an identifier or a date
# the row can't be tied to a real order or placed in time, and guessing
# either one would invent data. 
df = df.dropna(subset=["order_id", "order_date"])
print("Shape after dropping essential-column rows:", df.shape)

# unit_price arrives as text ("$1,299.00"), and text has no mean, so strip
# "$" and "," and make it numeric first. errors="coerce" turns junk into NaN.
df["unit_price"] = pd.to_numeric(
    df["unit_price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False),
    errors="coerce"
)
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")

# FILL numeric gaps with the column mean: only a few are missing, so the
# mean keeps those rows without shifting the column's average. 
# quantity_sold's mean ignores 9999 placeholders, which would drag it way up. 
df["unit_price"] = df["unit_price"].fillna(df["unit_price"].mean())
qty_mean = df.loc[df["quantity_sold"] != 9999, "quantity_sold"].mean()
df["quantity_sold"] = df["quantity_sold"].fillna(round(qty_mean))
print(df[["unit_price", "quantity_sold"]].isnull().sum())