import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

x = np.array([2, 3, 5, 7, 9])
y = np.array([50, 55, 65, 72, 80])

n = len(x)
x_mean = np.mean(x)
y_mean = np.mean(y)

b = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean)**2)
a = y_mean - b * x_mean

y_pred = a + b * x
residuals = y - y_pred

SSE = np.sum((y - y_pred)**2)
SSR = np.sum((y_pred - y_mean)**2)
SST = np.sum((y - y_mean)**2)

R2 = SSR / SST
SE = np.sqrt(SSE / (n - 2))
SE_b = SE / np.sqrt(np.sum((x - x_mean)**2))
t_b = b / SE_b

x_new = 10
y_new = a + b * x_new

print(f"Intercept (a): {a:.4f}")
print(f"Slope (b): {b:.4f}")
print(f"Regression Equation: ŷ = {a:.2f} + {b:.2f}x\n")
print("--- Regression Metrics ---")
print(f"SSE: {SSE:.4f}")
print(f"SSR: {SSR:.4f}")
print(f"SST: {SST:.4f}")
print(f"R²: {R2:.4f}")
print(f"Standard Error: {SE:.4f}")
print(f"SE(b): {SE_b:.4f}")
print(f"t(b): {t_b:.4f}")
print(f"\nPredicted value at x = 10: {y_new:.4f}")

plt.figure(figsize=(8,6))
plt.scatter(x, y, color='blue', label='Actual Data')
plt.plot(x, y_pred, color='red', label='Regression Line')
plt.scatter(x_new, y_new, color='green', s=100, marker='o', label=f'Predicted (x=10, ŷ={y_new:.2f})')
plt.title("Simple Linear Regression", fontsize=14)
plt.xlabel("X values")
plt.ylabel("Y values")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
