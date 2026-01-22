import pandas as pd
from sklearn.preprocessing import StandardScaler
readcsv = pd.read_csv("input.csv") 
print("Original DataFrame:")
print(readcsv.head(), "\n")
numeric_cols = readcsv.select_dtypes(include=['int64', 'float64']).columns
print("Numeric columns to scale:", numeric_cols, "\n")
scaler = StandardScaler()
readcsv[numeric_cols] = scaler.fit_transform(readcsv[numeric_cols])
print("DataFrame after Feature Scaling (StandardScaler):")
print(readcsv.head())
