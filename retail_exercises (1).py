import pandas as pd

# EXERCISE 1 — Load it
df = pd.read_csv("data/retail_sales.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)


# EXERCISE 2 — Filter by region
south = df[df["region"] == "South"]

print("\nNumber of South rows:")
print(len(south))

print("\nFirst 5 South rows:")
print(south.head())
