import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# -------------------------------
# Dataset
# -------------------------------
data = {
    "Population": [10000, 15000, 20000, 9000],
    "Years": [5, 6, 6, 5],
    "Profit": [10000, 12000, 13000, 12000]
}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

# -------------------------------
# Multiple Linear Regression
# -------------------------------
X = df[["Population", "Years"]]
y = df["Profit"]

model = LinearRegression()
model.fit(X, y)

# Predict Missing Value
population = 12000
years = 4

predicted_profit = model.predict([[population, years]])

print("\nPredicted Profit for")
print("Population =", population)
print("Years =", years)
print("Profit =", predicted_profit[0])

# -------------------------------
# Performance Evaluation
# -------------------------------
y_pred = model.predict(X)

mse = mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)

print("\nMean Squared Error (MSE):", mse)
print("R2 Score:", r2)

# -------------------------------
# Plot (Population vs Profit)
# -------------------------------
simple_model = LinearRegression()
simple_model.fit(df[["Population"]], y)

simple_pred = simple_model.predict(df[["Population"]])

plt.scatter(df["Population"], y, color="blue", label="Actual Data")
plt.plot(df["Population"], simple_pred, color="red", label="Regression Line")

plt.xlabel("Population")
plt.ylabel("Profit")
plt.title("Linear Regression")
plt.legend()
plt.show()