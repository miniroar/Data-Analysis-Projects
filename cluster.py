"""K-means segmentation of wholesale customers by annual spending."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("customers.csv")
spend = df.drop(columns=["Channel", "Region"])
X = StandardScaler().fit_transform(np.log1p(spend))  # log reduces skew

scores = {}
for k in range(2, 8):
    labels = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X)
    scores[k] = silhouette_score(X, labels)
    print(f"k={k} silhouette={scores[k]:.3f}")

best_k = max(scores, key=scores.get)
df["Cluster"] = KMeans(n_clusters=best_k, n_init=10, random_state=42).fit_predict(X)
print(f"{len(df)} customers, chosen k={best_k}")
print(df.groupby("Cluster")[spend.columns].median())
print(df["Cluster"].value_counts())

xy = PCA(n_components=2).fit_transform(X)
sns.scatterplot(x=xy[:, 0], y=xy[:, 1], hue=df["Cluster"], palette="deep")
plt.title("Customer segments (PCA view)")
plt.xlabel("Component 1")
plt.ylabel("Component 2")
plt.savefig("segments.png", dpi=150)
