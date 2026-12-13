"""Practical 6: Sales Data Clustering (K-Means)."""

# 1. Import libraries
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def main():
    # 2. Load dataset
    csv_path = Path(__file__).with_name("sales_data_sample.csv")
    df = pd.read_csv(csv_path, encoding="latin1")

    # 3. Preprocess data
    df = df.drop(columns=["ORDERNUMBER", "ORDERLINENUMBER"])
    X = df.select_dtypes(include="number").dropna(axis=1, how="all")
    X = X.fillna(X.median())

    # 4. Scale data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 5. Define models (use Elbow Method to choose k)
    inertias = []
    for k in range(1, 11):
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X_scaled)
        inertias.append(km.inertia_)

    plt.plot(range(1, 11), inertias, marker="o")
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters (k)")
    plt.ylabel("Inertia")
    plt.grid(True)
    plt.show()

    models = {
        "K-Means (k=3)": KMeans(n_clusters=3, random_state=42, n_init=10),
    }

    # 6. Train and evaluate models
    for name, model in models.items():
        y_pred = model.fit_predict(X_scaled)
        print(f"\n--- {name} ---")
        print("Cluster Counts:\n", pd.Series(y_pred).value_counts().sort_index())

        points = PCA(n_components=2).fit_transform(X_scaled)
        plt.scatter(points[:, 0], points[:, 1], c=y_pred, cmap="viridis", s=20)
        plt.title(f"{name} Clusters")
        plt.xlabel("PC 1")
        plt.ylabel("PC 2")
        plt.show()


if __name__ == "__main__":
    main()
