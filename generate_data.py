import pandas as pd
import numpy as np

np.random.seed(42)

regions = ["North", "South", "East", "West", "Central"]
categories = {
    "Electronics": ["Laptop", "Smartphone", "Headphones", "Smart Watch", "Tablet"],
    "Furniture": ["Office Chair", "Desk", "Bookshelf", "Sofa", "Dining Table"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Groceries": ["Coffee", "Snacks", "Beverages", "Cereal", "Spices"],
    "Stationery": ["Notebook", "Pen Set", "Backpack", "Desk Organizer", "Sticky Notes"],
}

n_rows = 3000
dates = pd.date_range(start="2023-01-01", end="2024-12-31", freq="D")

rows = []
order_id = 1000

for _ in range(n_rows):
    date = np.random.choice(dates)
    region = np.random.choice(regions)
    category = np.random.choice(list(categories.keys()))
    product = np.random.choice(categories[category])
    quantity = np.random.randint(1, 15)

    base_price = {
        "Electronics": np.random.uniform(80, 1200),
        "Furniture": np.random.uniform(60, 800),
        "Clothing": np.random.uniform(10, 120),
        "Groceries": np.random.uniform(5, 60),
        "Stationery": np.random.uniform(3, 50),
    }[category]

    sales = round(base_price * quantity, 2)
    margin = np.random.uniform(0.05, 0.35)
    profit = round(sales * margin, 2)

    rows.append({
        "Order_ID": f"ORD-{order_id}",
        "Order_Date": pd.to_datetime(date),
        "Region": region,
        "Category": category,
        "Product": product,
        "Quantity": quantity,
        "Sales": sales,
        "Profit": profit,
    })
    order_id += 1

df = pd.DataFrame(rows)
df = df.sort_values("Order_Date").reset_index(drop=True)
df.to_csv("data/sales_data.csv", index=False)
print(df.shape)
print(df.head())
