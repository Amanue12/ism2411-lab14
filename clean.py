import pandas as pd

# Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")
print("=== .info() ===")
df.info()

print("\n=== .isnull().sum() ===")
print(df.isnull().sum())

#Exercise 2: Standardize column names 
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
print("\nUpdated columns:", list(df.columns))

#Exercise 3: Handle missing values 
shape_before = df.shape
print("shape before dropping essential missing rows:", shape_before)

df = df.dropna(subset=["order_id", "order_date"])

for col in ["unit_price", "quanitity_sold"]:
    if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].mean())

shape_after = df.shape
print("Shape after dropping essential missing rows:", shape_after)
print("Missing values in essential columns:", df[["order_id", "order_date"]].isnull().sum().to_dict())

#Exercise 4: Fix types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
nat_count = df["order_date"].isna().sum()
print(f"\nNumber of order_date values that became NaT: {nat_count}")

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").astype(float)

df["unit_price"] = df["unit_price"].fillna(df["unit_price"].mean())
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce").fillna(0).astype(int)

df["revenue"] = df["unit_price"] * df["quantity_sold"]

print("\ndtypes after type fixes:")
print(df.dtypes)

#Exercise 5: Check duplicates
dup_count = df.duplicated().sum()
print(f"\nDuplicate rows found: {dup_count}")
if dup_count > 0:
    df = df.drop_duplicates()
    print(f"Shape after duplicate check:", df.shape)

#Exercise 6: Describe & filter placeholder errors 
    print("\n=== .describe() ===")
    print(df.describe(include="all"))

    df = df[df["quantity_sold"] != 9999]

#Exercise 7: Save & reload to verify 
output_path = "data/clean_sales.csv"
df.to_csv(output_path, index=False)
print("\n=== Reload without parse_dates (.info()) ===")
reload_raw = pd.read_csv(output_path)
reload_raw.info()

print("\n=== Reload with parse_dates=['order_date'] (.info()) ===")
df_clean = pd.read_csv(output_path, parse_dates=["order_date"])
print("Final shape:", df_clean.shape)


#Reflection Questions 

#Droppinf vs filling is most ambiguous because imputing values 
# can inrtoduce bias, whereas dropping rows loses data. On real data, I would 
#want to know how missingness happened , buisness rules for missing
# fileds, and whether missing rows skew specific segments or time periods 



# A reader who doesn't know the dataset needs the business or data-integrity reason behind
# each step are kept instead of treated as errors.

# Seeing extreme/placeholder values alongside negative values/returns and wide spreads between 
# typical values and extremes that weren't obvious just from looking at column types
