import pandas as pd

# Load the dataset
data = pd.read_csv("sales_data.csv")

print("\n--- SALES DATA PREVIEW ---")
print(data.head())

# Total sales
total_sales = data["Total_Sales"].sum()

# Average sales
average_sales = data["Total_Sales"].mean()

# Best selling product
best_product = data.groupby("Product")["Quantity"].sum().idxmax()

print("\n--- SALES ANALYSIS RESULTS ---")
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Best Selling Product:", best_product)