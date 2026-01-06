import pandas as pd
import matplotlib.pyplot as plt
import os

# Load data
df = pd.read_csv("E:\develper arena\week4\data\sales_data.csv")

# Validation
if df.isnull().any().any():
    raise ValueError("Dataset contains missing values")

# Analysis
sales_by_product = df.groupby("Product")["Total_Sales"].sum()
sales_by_region = df.groupby("Region")["Total_Sales"].sum()

# Create visualizations folder if not exists
os.makedirs("visualizations", exist_ok=True)

# Chart 1: Bar Chart - Sales by Product
plt.figure()
sales_by_product.plot(kind="bar")
plt.title("Total Sales by Product")
plt.ylabel("Revenue")
plt.xlabel("Product")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

# Chart 2: Pie Chart - Sales by Region
plt.figure()
sales_by_region.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution by Region")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_by_region.png")
plt.close()

print("Analysis complete. Charts saved to visualizations/")
