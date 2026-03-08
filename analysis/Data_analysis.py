import pandas as pd
import matplotlib.pyplot as plt

# Create Sample Data

data = {
    "product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet"],
    "sales": [1200, 800, 400, 1500, 900, 500],
    "region": ["Cairo", "Giza", "Alex", "Cairo", "Giza", "Alex"]
}

df = pd.DataFrame(data)

print("Dataset")
print(df)

# ----------------------
# Exploratory Data Analysis
# ----------------------

total_sales = df.groupby("product")["sales"].sum()

print("\nTotal Sales by Product")
print(total_sales)

# ----------------------
# Visualization
# ----------------------

total_sales.plot(kind="bar")

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()
