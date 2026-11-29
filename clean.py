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