import pandas as pd

# ---- Exercise 1: Load it ----
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:\n", df.dtypes)

#---- Exercise 2: Filter by region ----
south = df[df['region'] == 'South']
print("South row count:", len(south))
print(south.head())