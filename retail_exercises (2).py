import pandas as pd

# EXERCISE 1 — Load it
df = pd.read_csv("data/retail_sales.csv")

print("EXERCISE 1")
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

print("\nEXERCISE 2")
print("Number of South rows:")
print(len(south))

print("\nFirst 5 South rows:")
print(south.head())


# EXERCISE 3 — Top 5 by revenue
top5 = df.sort_values("revenue", ascending=False).head(5)

print("\nEXERCISE 3")
print("Five rows with the highest revenue:")
print(top5)
print("\nNote: The index values are the original row indexes; they are not reset to 0–4.")


# EXERCISE 4 — Two-condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print("\nEXERCISE 4")
print("Number of rows that are South AND have revenue greater than 1000:")
print(len(big_south))

print("\nFirst 5 matching rows:")
print(big_south.head())
