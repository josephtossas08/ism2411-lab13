# SELF-ASSESSMENT
#
# 1. What does a boolean filter do?
# A boolean filter checks a condition for each row and keeps only the rows
# where the condition is True. For example, df[df["region"] == "South"]
# keeps only the rows where the region is South.
#
# 2. What is the difference between df["revenue"] and df[["revenue"]]?
# df["revenue"] returns a pandas Series.
# df[["revenue"]] returns a DataFrame with one column.
# This distinction matters when another operation expects a DataFrame,
# or when the shape and structure of the result matter.
#
# 3. Why choose pandas instead of Excel for this task?
# Pandas makes it easy to repeat data tasks quickly and consistently.
# With a few lines of Python, I can filter, sort, calculate new columns,
# and save results across thousands of rows without doing each step manually.
#
# ------------------------------------------------------------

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

# EXERCISE 5 — A new column
df["per_unit"] = df["revenue"] / df["quantity"]

print("\nEXERCISE 5")
print("First 5 rows with the new per_unit column:")
print(df.head())

print("\nMean per_unit value:")
print(df["per_unit"].mean())


# EXERCISE 6 — Unique values
print("\nEXERCISE 6")
print("Distinct region values:")
print(df["region"].unique())

print("\nCount of rows for each region:")
print(df["region"].value_counts())

# EXERCISE 7 — Select columns
selected_columns = df[["region", "product", "revenue"]]

print("\nEXERCISE 7")
print("Shape of the DataFrame with only region, product, and revenue:")
print(selected_columns.shape)


# EXERCISE 8 — Save
df.to_csv("data/explored.csv", index=False)

print("\nEXERCISE 8")
print("Saved the DataFrame to data/explored.csv")

from pathlib import Path
output_file = Path("data/explored.csv")
print("Does the output file exist?")
print(output_file.exists())
