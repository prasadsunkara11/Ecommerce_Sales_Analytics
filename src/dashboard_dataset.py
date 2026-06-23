import pandas as pd

df = pd.read_csv(
    "data/processed/orders_cleaned.csv",
    parse_dates=[
        "Order Date",
        "Ship Date"
    ]
)

print(df.shape)
df["Profit Margin"] = (
    df["Profit"] /
    df["Sales"]
) * 100
df["Average Order Value"] = (
    df["Sales"] /
    df["Quantity"]
)
df = df.sort_values(
    "Order Date"
)

df["Sales Growth"] = (
    df["Sales"]
    .pct_change()
    * 100
)
print(df.head())
print(df.info())
df.to_csv(
    "data/processed/dashboard_data.csv",
    index=False
)

print(
    "dashboard_data.csv created successfully!"
)