from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster

def perform_kmeans(data):
    """
    Perform KMeans clustering and return cluster labels and centers.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    return {
        "cluster_centers": kmeans.cluster_centers_.tolist(),
        "labels": data['Cluster'].tolist()
    }

def perform_hierarchical(data):
    """
    Perform hierarchical clustering and return cluster labels.
    """
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    linked = linkage(X, method='ward')

    # Assign cluster labels based on a threshold
    cluster_labels = fcluster(linked, t=3, criterion='maxclust')
    data['Cluster'] = cluster_labels

    return {
        "labels": cluster_labels.tolist()
    }
