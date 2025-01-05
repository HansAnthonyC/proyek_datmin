from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import pandas as pd

def perform_kmeans(data, n_clusters=3):
    """
    Perform K-Means clustering on the dataset.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    # Cluster description
    cluster_summary = (
        data.groupby('Cluster')
        .size()
        .reset_index(name='Count')
        .assign(Description=lambda df: df['Cluster'].map({
            0: "High Income, Low Spending",
            1: "Medium Income, Medium Spending",
            2: "Low Income, High Spending"
        }))
    )
    return cluster_summary, data

def perform_hierarchical(data, n_clusters=3):
    """
    Perform Hierarchical clustering on the dataset.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]

    if X.isnull().values.any():
        print("Warning: Data contains NaN values. Filling NaN with mean.")
        X = X.fillna(X.mean())

    linked = linkage(X, method='ward')
    cluster_labels = fcluster(linked, t=n_clusters, criterion='maxclust')

    data['Cluster'] = cluster_labels
    return {
        "labels": cluster_labels.tolist()
    }