import pandas as pd
import matplotlib.pyplot as plt

# Import data
df = pd.read_csv("input.csv")
print(df.columns)

# Example: Pie chart of Payment method counts
plt.pie(df['Unit price'].value_counts(), labels=df['Unit price'].value_counts().index,
        autopct='%1.1f%%', startangle=90)

plt.title("Pie Chart of Unit price")
plt.show()
