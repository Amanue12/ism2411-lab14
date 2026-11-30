# Exercise 1 - Load it 
import pandas as pd;

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes) 

# Exercise 2 - Filter by region

south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3 - Top 5 by revenue

top5_revenue = df.sort_values("revenue", ascending=False).head(5)
print(top5_revenue)

# Exercise 4 - Two-condition filter

big_south = df[(df["region"] == "South") & (df["revenue"] > 10000)]
print(len(big_south))
print(big_south.head())

# Exercise 5 - A new Column 
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

#Exercise 6 - Unique Values 
print(df["region"].unique())
print(df["region"].value_counts())

#Exercise 7 - Select Columns
subset = df[["region", "product", "revenue"]]
print(subset.shape)

#Exercise 8 - save 
df.to_csv("data/explored.csv", index=False)

# Reflection 
# A boolean filter check every row in a table against a 
# true or false rule and keeps only the rows where 
# the rule comes back true. 

# df["revenue"] returns a 1 dimensial series; a single 
# column with row labels, no table/ column
# df[["rveveue"]] returns a 2 dimensional dataframe; a table conatining 
# one or more selected columns

#Pandas, your steps are saved as code, so you can re-run the 
# exact same cleanup and math on new data 
# in one shot without messing up the origional file 
# Excel you have to click through menues and formulas 
# by hand every time