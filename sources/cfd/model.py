import numpy as np
import pandas as pd
from scipy.optimize import nnls

def bootstrap_nnls(X, y, n_bootstrap=2000, alpha=0.05, random_state=None):
    rng = np.random.default_rng(random_state)
    n_samples = len(y)
    coefs_bootstrap = np.empty((n_bootstrap, X.shape[1]))
    
    for i in range(n_bootstrap):
        indices = rng.choice(n_samples, size=n_samples, replace=True)
        X_boot = X[indices]
        y_boot = y[indices]
        coefs_b, _ = nnls(X_boot, y_boot)
        coefs_bootstrap[i] = coefs_b
    
    lower_bounds = np.percentile(coefs_bootstrap, 100 * (alpha / 2), axis=0)
    upper_bounds = np.percentile(coefs_bootstrap, 100 * (1 - alpha / 2), axis=0)
    
    p_values = []
    for j in range(X.shape[1]):
        coef_dist = coefs_bootstrap[:, j]
        prop_less_equal_0 = np.mean(coef_dist <= 0)
        prop_greater_equal_0 = np.mean(coef_dist >= 0)
        p_val = 2 * min(prop_less_equal_0, prop_greater_equal_0)
        p_values.append(min(p_val, 1.0))
    
    return lower_bounds, upper_bounds, np.array(p_values)

# Load data
df = pd.read_csv('data.csv')

# Prepare feature matrix and target vector
X = df.drop(columns=['cycles']).values
y = df['cycles'].values

# Fit NNLS model
coefs, _ = nnls(X, y)

# Predictions
y_pred = X.dot(coefs)

# Calculate metrics
ss_res = np.sum((y - y_pred) ** 2)
ss_tot = np.sum((y - np.mean(y)) ** 2)
r_squared = 1 - ss_res / ss_tot

rmse = np.sqrt(np.mean((y - y_pred) ** 2))

n = len(y)
p = X.shape[1]
adj_r_squared = 1 - (1 - r_squared) * (n - 1) / (n - p - 1)

residuals = y - y_pred

explained_variance = np.sum((y_pred - np.mean(y)) ** 2)
unexplained_variance = ss_res
f_stat = (explained_variance / p) / (unexplained_variance / (n - p - 1))

# Bootstrap confidence intervals and empirical p-values
lower_ci, upper_ci, p_values = bootstrap_nnls(X, y, n_bootstrap=2000, alpha=0.05, random_state=42)

# Get feature names
column_names = df.drop(columns=['cycles']).columns

# Print model summary
print("Model Summary:")
print("----------------------------------------------------")

print("\nCoefficients with 95% Bootstrap CI and Empirical p-values:")
print(f"{'Feature':<20} {'Coef':>10} {'Lower CI':>12} {'Upper CI':>12} {'p-value':>10}")
for name, coef, low, up, p in zip(column_names, coefs, lower_ci, upper_ci, p_values):
    print(f"{name:<20} {coef:10.4f} {low:12.4f} {up:12.4f} {p:10.4f}")

print(f"\nR-squared: {r_squared:.4f}")
print(f"Adjusted R-squared: {adj_r_squared:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"Residuals (first 5): {residuals[:5]}")
print(f"F-statistic: {f_stat:.4f}")
