# Experiment 3: Outlier Detection and Handling (Python) with Screen Plotter
import pandas as pd
import os

file = "input.csv"
if not os.path.exists(file):
    print("File not found. Please check the filename and path.")
    exit()
df = pd.read_csv(file)
print("\nColumns in the file:", df.columns.tolist())
col = input("Enter the column name to check outliers: ")

if col not in df.columns:
    print("Column not found. Please check the column name.")
    exit()
if not pd.api.types.is_numeric_dtype(df[col]):
    print("Selected column is not numeric. Please select a numeric column.")
    exit()

Q1 = df[col].quantile(0.25)
Q3 = df[col].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
print("\nOutliers detected using IQR method:")
print(outliers)

df_clean = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
print(f"\nDataset after removing outliers: {df_clean.shape[0]} rows")
print("\nFirst 5 rows after cleaning:\n", df_clean.head())
