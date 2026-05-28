import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Load dataset
data = pd.read_csv("data/sales_data.csv")

# Features and target
X = data[["Advertising", "Price"]]
y = data["Sales"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Error checking
error = mean_absolute_error(y_test, predictions)

print("\nMODEL PERFORMANCE")
print("Mean Absolute Error:", error)

# Predict new sales
new_data = [[120, 48]]

predicted_sales = model.predict(new_data)

print("\nPREDICTED SALES FOR:")
print("Advertising = 120")
print("Price = 48")

print("Predicted Sales =", predicted_sales[0])