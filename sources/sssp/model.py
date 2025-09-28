import numpy as np
import pandas as pd
from scipy.optimize import nnls

def bootstrap_nnls(X, y, n_bootstrap=1000, alpha=0.05):
    n_samples = len(y)
    coefs_bootstrap = []

    for _ in range(n_bootstrap):
        # Sample indices with replacement
        sample_indices = np.random.choice(n_samples, n_samples, replace=True)
        X_sample = X[sample_indices]
        y_sample = y[sample_indices]
        
        # Fit NNLS on bootstrap sample
        coefs_sample, _ = nnls(X_sample, y_sample)
        coefs_bootstrap.append(coefs_sample)
    
    coefs_bootstrap = np.array(coefs_bootstrap)
    # Calculate bootstrap confidence intervals
    lower = np.percentile(coefs_bootstrap, 100 * alpha / 2, axis=0)
    upper = np.percentile(coefs_bootstrap, 100 * (1 - alpha / 2), axis=0)
    
    # Calculate p-values as proportion of bootstrap samples <= 0 (one-sided test)
    p_values = np.mean(coefs_bootstrap <= 0, axis=0)
    
    return lower, upper, p_values

def print_model(df, n_bootstrap=1000, alpha=0.05):
    X = df.drop(columns=['cycles']).values
    y = df['cycles'].values

    coefs, _ = nnls(X, y)
    y_pred = X.dot(coefs)

    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1 - ss_res / ss_tot
    rmse = np.sqrt(np.mean((y - y_pred) ** 2))

    n = len(y)
    p = X.shape[1]
    adj_r_squared = 1 - (1 - r_squared) * (n - 1) / (n - p - 1)

    residuals = y - y_pred
    explained_variance = np.sum((y_pred - np.mean(y)) ** 2)
    unexplained_variance = np.sum(residuals ** 2)
    f_stat = (explained_variance / unexplained_variance) * (n - p - 1) / p

    # Bootstrap CI and p-values
    lower_ci, upper_ci, p_values_boot = bootstrap_nnls(X, y, n_bootstrap, alpha)

    column_names = df.drop(columns=['cycles']).columns

    print("Model Summary:")
    print("----------------------------------------------------")
    print("\nCoefficients:")
    for coef, col_name, low, up in zip(coefs, column_names, lower_ci, upper_ci):
        print(f"{col_name}: {coef:.4f} (CI: {low:.4f} to {up:.4f})")
    print(f"\nR-squared: {r_squared:.4f}")
    print(f"Adjusted R-squared: {adj_r_squared:.4f}")
    print(f"RMSE: {rmse:.4f}")
    print(f"Residuals (first 5): {residuals[:5]}")
    print(f"F-statistic: {f_stat:.4f}")
    print("\nBootstrap p-values (one-sided):")
    for p_val, col_name in zip(p_values_boot, column_names):
        print(f"P-value for {col_name}: {p_val:.4e}")

# Usage:
df = pd.read_csv('data.csv')
df1 = pd.read_csv('phase1.csv')
df2 = pd.read_csv('phase2.csv')
df3 = pd.read_csv('phase3.csv')

print_model(df)
print('\n\n')
print_model(df1)
print('\n\n')
print_model(df2)
print('\n\n')
print_model(df3)
print('\n\n')
