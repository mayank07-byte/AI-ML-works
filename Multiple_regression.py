import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x1 = np.array([2, 3, 5, 7, 9])
x2 = np.array([60, 65, 70, 80, 85])
y = np.array([50, 55, 65, 72, 80])

n = len(y)
X = np.column_stack((np.ones(n), x1, x2))
beta = np.linalg.inv(X.T @ X) @ X.T @ y
y_pred = X @ beta
residuals = y - y_pred

SSE = np.sum(residuals**2)
SST = np.sum((y - np.mean(y))**2)
SSR = SST - SSE
R2 = SSR / SST

p = X.shape[1]
sigma2 = SSE / (n - p)
var_beta = sigma2 * np.linalg.inv(X.T @ X)
SE_beta = np.sqrt(np.diag(var_beta))
t_values = beta / SE_beta

print(f"β0 (Intercept): {beta[0]:.4f}")
print(f"β1 (x1 Coefficient): {beta[1]:.4f}")
print(f"β2 (x2 Coefficient): {beta[2]:.4f}")
print(f"Regression Equation: ŷ = {beta[0]:.2f} + {beta[1]:.2f}x1 + {beta[2]:.2f}x2\n")
print(f"SSE: {SSE:.4f}")
print(f"SSR: {SSR:.4f}")
print(f"SST: {SST:.4f}")
print(f"R²: {R2:.4f}")
print(f"σ²: {sigma2:.4f}")
print(f"SE(β): {SE_beta}")
print(f"t-values: {t_values}\n")

x1_new = 6
x2_new = 75
X_new = np.array([1, x1_new, x2_new])
y_new = X_new @ beta
print(f"Predicted value for x1={x1_new}, x2={x2_new}: ŷ = {y_new:.4f}")

fig = plt.figure(figsize=(9,7))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x1, x2, y, color='blue', label='Actual Data')
x1_grid, x2_grid = np.meshgrid(np.linspace(min(x1), max(x1), 10),
                               np.linspace(min(x2), max(x2), 10))
y_grid = beta[0] + beta[1]*x1_grid + beta[2]*x2_grid
ax.plot_surface(x1_grid, x2_grid, y_grid, color='red', alpha=0.5)
ax.scatter(x1_new, x2_new, y_new, color='green', s=100, label=f'Predicted (ŷ={y_new:.2f})')
ax.set_xlabel('x1')
ax.set_ylabel('x2')
ax.set_zlabel('y')
ax.set_title('Multiple Linear Regression Plane')
ax.legend()
plt.show()
