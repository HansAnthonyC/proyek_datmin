from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import matplotlib.pyplot as plt


def perform_kmeans(data):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(X)
    # Memastikan panjang X dan data cocok
    if len(X) == len(data):
        data.loc[:, 'Cluster'] = kmeans.predict(X)  # Menggunakan .loc untuk menetapkan nilai
    else:
        raise ValueError(f"Length of X ({len(X)}) does not match length of data ({len(data)}).")


    return {
        "cluster_centers": kmeans.cluster_centers_.tolist(),
        "labels": data['Cluster'].tolist()
   }


def perform_hierarchical(data):
   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]


   # Handle NaN values in the dataset
   if X.isnull().values.any():
       print("Warning: Data contains NaN values. Filling NaN with mean.")
       X = X.fillna(X.mean())  # Replace NaN with mean


   linked = linkage(X, method='ward')
   cluster_labels = fcluster(linked, t=3, criterion='maxclust')


   data['Cluster'] = cluster_labels


   return {
       "labels": cluster_labels.tolist()
   }


def plot_dendrogram(data):
   """
   Generate and save a dendrogram plot.
   """
   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
  
   # Handle NaN values
   if X.isnull().values.any():
       print("Warning: Data contains NaN values. Filling NaN with mean.")
       X = X.fillna(X.mean())  # Replace NaN with mean


   linked = linkage(X, method='ward')


   plt.figure(figsize=(10, 7))
   dendrogram(linked, orientation='top', distance_sort='descending', show_leaf_counts=True)
   plt.title("Hierarchical Clustering Dendrogram")
   plt.xlabel("Customer Index")
   plt.ylabel("Distance")
   plt.savefig("dendrogram.png")  # Save the dendrogram as an image