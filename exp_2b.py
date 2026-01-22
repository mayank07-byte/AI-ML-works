import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("input.csv")
print(df.columns) 
plt.bar(df['Unit price'], df['Tax 5%'], color="red")  
plt.title("Bar Plot of Unit price vs Tax 5%")
plt.xlabel("Unit price")
plt.ylabel("Tax 5%")
plt.show()
