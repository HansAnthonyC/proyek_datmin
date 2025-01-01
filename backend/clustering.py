from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, dendrogram

def perform_kmeans(data):
    """
    Perform KMeans clustering and return cluster labels and centers.
    """
    print("Performing K-Means clustering...")
    print(data.head())  # Debug log untuk memeriksa data

    # Gunakan kolom numerik yang relevan
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    return {"cluster_centers": kmeans.cluster_centers_.tolist(), "labels": data['Cluster'].tolist()}

def perform_hierarchical(data):
    """
    Perform hierarchical clustering and return dendrogram as JSON (example only).
    """
    print("Performing Hierarchical clustering...")
    print(data.head())  # Debug log untuk memeriksa data

    # Gunakan kolom numerik yang relevan
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    linked = linkage(X, method='ward')

    return {"dendrogram": "Generated dendrogram. Use plt.show() to display."}
