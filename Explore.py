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

# --- Exercise 3: Top 5 by revenue ----
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

# ---- Exercise 4: Two-condition filter ----
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("Big South row count:", len(big_south))
print(big_south.head())

# ---- Exercise 5: A new column ----
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

# ---- Exercise 6: Unique values ----
print(df['region'].unique())
print(df['region'].value_counts())

# ---- Exercise 7: Select columns ----
subset = df[['region', 'product', 'revenue']]
print("subset shape:", subset.shape)

# ---- Exercise 8: Save ----
df.to_csv('data/explored.csv', index=False)
print("Saved data/explored.csv successully.")


''''
1. A boolean filter basically looks over each row and makes sure to remove the rows that don't
have a True to them.
2. df["revenue"] vs df[["revenue"]] is basically a 1-d output vs a 2-d output.
The second one is better if I were to select multiple data frames/columns.
3. Pandas over Excel any day ending in Y. i don't feel like going through each method,
checking for errors in each row, when pandas can just pick it out for you and run it smoothly
in seconds.
'''