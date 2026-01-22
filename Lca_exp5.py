from scipy.io import arff
import pandas as pd
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

data, meta = arff.loadarff(r'C:\Users\Mayank Tanishk\OneDrive\Desktop\@RELATION iris.arff')
df = pd.DataFrame(data)
df['class'] = df['class'].str.decode('utf-8')

print("Dataset Preview:")
print(df.head())

X = df.iloc[:, :-1].values
y = df.iloc[:, -1].values

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

plt.figure(figsize=(8,6))
for label in df['class'].unique():
    mask = df['class'] == label
    plt.scatter(X_pca[mask, 0], X_pca[mask, 1], label=label, edgecolors='k')

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA Visualization of Iris Dataset (from ARFF)")
plt.legend()
plt.show()
