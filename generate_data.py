import pandas as pd
import numpy as np

np.random.seed(42)

rows = 6000

data = {
    "date": pd.date_range(start="2023-01-01", periods=rows, freq="D"),
    "product": np.random.choice(["Laptop", "Phone", "Tablet", "Shoes", "Shirt", "Watch"], rows),
    "category": np.random.choice(["Electronics", "Fashion", "Accessories"], rows),
    "region": np.random.choice(["North", "South", "East", "West"], rows),
    "customer_type": np.random.choice(["Individual", "Business"], rows),
    "units": np.random.randint(1, 10, rows),
    "unit_price": np.random.randint(500, 50000, rows),
    "discount": np.round(np.random.uniform(0, 0.2, rows), 2)
}

df = pd.DataFrame(data)
df.to_csv("data/sales.csv", index=False)

print("✅ 6000+ dataset created successfully!")
