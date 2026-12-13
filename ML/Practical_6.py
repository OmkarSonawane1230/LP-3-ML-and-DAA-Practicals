import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# Keep usable numeric features and scale them for distance-based clustering.
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
numeric = df.select_dtypes(include="number").drop(
    columns=[c for c in ["ORDERNUMBER", "ORDERLINENUMBER"] if c in df.columns], errors="ignore"
)
numeric = numeric.dropna(axis=1, how="all").fillna(numeric.median())
if numeric.shape[1] < 2:
    raise ValueError("The dataset needs at least two usable numeric columns.")
X_scaled = StandardScaler().fit_transform(numeric)
print("Features used:", list(numeric.columns))

# Use the elbow plot to choose a suitable number of clusters.
max_k = min(10, len(numeric) - 1)
inertias = []
for k in range(1, max_k + 1):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertias.append(km.inertia_)
plt.plot(range(1, max_k + 1), inertias, marker="o")
plt.xlabel("Number of clusters (k)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.grid(True)
plt.show()

# Set k after inspecting the elbow, then fit K-Means.
k = 3
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
labels = kmeans.fit_predict(X_scaled)
print("Rows in each cluster:\n", pd.Series(labels).value_counts().sort_index())

# Reduce features to two dimensions to visualize the clusters.
points = PCA(n_components=2).fit_transform(X_scaled)
plt.scatter(points[:, 0], points[:, 1], c=labels, cmap="viridis", s=20)
plt.xlabel("Principal component 1")
plt.ylabel("Principal component 2")
plt.title("Sales Data Clusters")
plt.show()