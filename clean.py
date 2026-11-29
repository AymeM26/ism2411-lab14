import pandas as pd

print("---Exercise 1: Inspect---")
df=pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())