# Experiment 1: Import and Export Data using Pandas

import pandas as pd
df = pd.read_csv("input.csv")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])
print("\nColumn Names:\n", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nFirst Five Rows:\n", df.head())
print("\nLast Five Rows:\n", df.tail())
print("\nSize of Dataset (total elements):", df.size)
print("\nMissing Values in Each Column:\n", df.isnull().sum())
print("\nTotal Missing Values in Dataset:", df.isnull().sum().sum())

print("\nSum of Numerical Columns:\n", df.sum(numeric_only=True))
print("\nAverage (Mean) of Numerical Columns:\n", df.mean(numeric_only=True))
print("\nMedian of Numerical Columns:\n", df.median(numeric_only=True))
print("\nStandard Deviation of Numerical Columns:\n", df.std(numeric_only=True))
print("\nVariance of Numerical Columns:\n", df.var(numeric_only=True))
print("\nMinimum Values of Numerical Columns:\n", df.min(numeric_only=True))
print("\nMaximum Values of Numerical Columns:\n", df.max(numeric_only=True))

print("\nCorrelation Matrix:\n", df.corr(numeric_only=True))
print("\nCovariance Matrix:\n", df.cov(numeric_only=True))

print("\nUnique Values in Each Column:\n", df.nunique())
print("\nValue Counts for Categorical Columns:\n")
for col in df.select_dtypes(include=['object']).columns:
    print(f"Column: {col}\n{df[col].value_counts()}\n")

df.to_csv("output.csv", index=False)
print("\nData exported successfully to 'output.csv'")

