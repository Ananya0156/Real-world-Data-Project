import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data/sales_data.csv")

# Display first rows
print("\nFIRST 5 ROWS:")
print(data.head())

# Dataset info
print("\nDATA INFORMATION:")
print(data.info())

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(data.describe())

# Plot Advertising vs Sales
plt.figure(figsize=(8,5))
plt.scatter(data["Advertising"], data["Sales"])
plt.title("Advertising vs Sales")
plt.xlabel("Advertising Budget")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# Plot Price vs Sales
plt.figure(figsize=(8,5))
plt.plot(data["Price"], data["Sales"], marker='o')
plt.title("Price vs Sales")
plt.xlabel("Price")
plt.ylabel("Sales")
plt.grid(True)
plt.show()