import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv(
    "data/processed/orders_cleaned.csv",
    parse_dates=["Order Date", "Ship Date"]
)

print(df.shape)
customers = df[
    [
        "Customer ID",
        "Customer Name",
        "Segment",
        "Country",
        "City",
        "State",
        "Postal Code",
        "Region"
    ]
].drop_duplicates()

print(customers.shape)
print(customers.head())
products = df[
    [
        "Product ID",
        "Category",
        "Sub-Category",
        "Product Name"
    ]
].drop_duplicates()

print(products.shape)
print(products.head())
orders = df[
    [
        "Row ID",
        "Order ID",
        "Order Date",
        "Ship Date",
        "Ship Mode",
        "Customer ID",
        "Product ID",
        "Sales",
        "Quantity",
        "Discount",
        "Profit",
        "Order Year",
        "Order Month",
        "Order Quarter",
        "Profit Margin"
    ]
]

print(orders.shape)
print(orders.head())
conn = sqlite3.connect(
    "database/ecommerce.db"
)
customers.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

products.to_sql(
    "products",
    conn,
    if_exists="replace",
    index=False
)

orders.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

print("Tables loaded successfully!")
query = """
SELECT name
FROM sqlite_master
WHERE type='table';
"""

tables = pd.read_sql(
    query,
    conn
)

print(tables)
conn.close()