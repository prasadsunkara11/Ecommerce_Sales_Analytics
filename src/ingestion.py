import pandas as pd

# Load dataset
df = pd.read_csv(
    "data/raw/SampleSuperstore.csv",
    encoding="cp1252"
)

print("Shape:", df.shape)
print(df.head())
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print(
    "\nDuplicate Rows:",
    df.duplicated().sum()
)
df["Order Date"] = pd.to_datetime(
    df["Order Date"]
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"]
)
print(df.dtypes)
df["Order Year"] = (
    df["Order Date"].dt.year
)
df["Order Month"] = (
    df["Order Date"]
    .dt.month_name()
)
df["Order Quarter"] = (
    df["Order Date"]
    .dt.quarter
)
df["Profit Margin"] = (
    df["Profit"] /
    df["Sales"]
) * 100
print(df.head())
print(df.info())
df.to_csv(
    "data/processed/orders_cleaned.csv",
    index=False
)

print(
    "orders_cleaned.csv created successfully!"
)