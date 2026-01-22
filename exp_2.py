#Experiment 2 to plot piechart and bar graph using previous excel file
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("input.csv")
print("Columns in dataset:", df.columns)

col_numeric = "Unit price"
col_numeric2 = "Tax 5%"

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].pie(df[col_numeric].value_counts(),
            labels=df[col_numeric].value_counts().index,
            autopct='%1.1f%%', startangle=90)
axes[0].set_title(f"Pie Chart of {col_numeric}")

axes[1].bar(df[col_numeric], df[col_numeric2], color="red")
axes[1].set_title(f"Bar Plot of {col_numeric} vs {col_numeric2}")
axes[1].set_xlabel(col_numeric)
axes[1].set_ylabel(col_numeric2)

plt.tight_layout()
plt.show()
