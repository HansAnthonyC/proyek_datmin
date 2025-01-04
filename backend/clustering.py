from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import matplotlib.pyplot as plt

def perform_kmeans(data, n_clusters=3):
    """
    Perform K-Means clustering on the dataset.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    print("Centroid Cluster:", kmeans.cluster_centers_)
    return {
        "cluster_centers": kmeans.cluster_centers_.tolist(),
        "labels": data['Cluster'].tolist()
    }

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