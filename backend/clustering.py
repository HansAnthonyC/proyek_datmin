from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster

def perform_kmeans(data):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    return {
        "cluster_centers": kmeans.cluster_centers_.tolist(),
        "labels": data['Cluster'].tolist()
    }

def perform_hierarchical(data):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    linked = linkage(X, method='ward')

    cluster_labels = fcluster(linked, t=3, criterion='maxclust')
    data['Cluster'] = cluster_labels

    return {
        "labels": cluster_labels.tolist()
    }
