from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import pandas as pd
import numpy as np

def clean_data_for_json(data):
    """
    Convert NaN, Infinity, or other invalid JSON values to valid formats.
    """
    return np.nan_to_num(data, nan=0, posinf=0, neginf=0).tolist()

def perform_kmeans(data, n_clusters=3):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'MntFishProducts', 'MntSweetProducts', 'MntGoldProds']]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(X)
    data['Cluster'] = kmeans.predict(X)

    return {
        "cluster_centers": clean_data_for_json(kmeans.cluster_centers_),
        "labels": clean_data_for_json(data['Cluster']),
    }

def perform_hierarchical(data, n_clusters=3):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'MntFishProducts', 'MntSweetProducts', 'MntGoldProds']]

    if X.isnull().values.any():
        X = X.fillna(X.mean())  # Handle missing values

    linked = linkage(X, method='ward')  # Generate linkage matrix
    cluster_labels = fcluster(linked, t=n_clusters, criterion='maxclust')

    return {
        "labels": clean_data_for_json(cluster_labels),
        "linkageData": clean_data_for_json(linked)
    }
