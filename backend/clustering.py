from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import pandas as pd

def perform_kmeans(data, n_clusters=3):
    """
    Perform K-Means clustering on the dataset.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts']]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    print("Centroid Cluster:", kmeans.cluster_centers_)
    return {
        "cluster_centers": kmeans.cluster_centers_.tolist(),
        "labels": data['Cluster'].tolist()
    }

def perform_hierarchical(data, n_clusters=3):
    from scipy.cluster.hierarchy import linkage, fcluster
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts']]

    if X.isnull().values.any():
        X = X.fillna(X.mean())  # Handle missing values

    linked = linkage(X, method='single')  # Generate linkage matrix
    cluster_labels = fcluster(linked, t=n_clusters, criterion='maxclust')

    return {
        "labels": cluster_labels.tolist(),
        "linkageData": linked.tolist()  # Convert linkage matrix to list for JSON serialization
    }