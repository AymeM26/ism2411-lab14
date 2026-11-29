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

print("---Exercise 4: Fix types---")
# pandas guesses one data format from the first row. so dates typed another
# way (03/14/2025) become NaT along with junk like "TBD".
raw_dates = df["order_date"].copy()
df["order_date"] = pd.to_datetime(raw_dates, errors="coerce")
print("Dates that became NaT (first pass):", df["order_date"].isnull().sum())

# Second pass: recover real dates typed as MM/DD/YYYY. Anything still NaT
# (e.g., "TBD") is genuinely unusable, so it's left as NaT instead of invented. 
retry = pd.to_datetime(raw_dates, format="%m/%d/%Y", errors="coerce")
df["order_date"] = df["order_date"].fillna(retry)
print("Dates still NaT after recovery:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("---Exercise 5: Check duplicates---")
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after drop_duplicates:", df.shape)

print("---Exercise 6: Describe---")
print(df.describe())

# Suspicious statistic 1: negative revenue. Business explanation: these are
# returns/refunds, real money that went back to customers, so I keep them. 
# Suspicious statistic 2: quantity_sold max of 9,999 (and a mean far above
# the median). Business explanation: a placeholder typed in by someone, not a 
# real order. It inflates revenue, so I drop these rows. 
df = df[df["quantity_sold"] != 9999]
print("Shape after dropping 9999 placeholders:", df.shape)

print("---Exercise 7: Save---")
df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
check.info() # order_date is text: a CSV file has no date type

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check.info() 