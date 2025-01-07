from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
import pandas as pd
from preprocess import preprocess_data

def save_dendrogram(data, columns_for_clustering, filename='dendrogram.png'):
    # Ambil data untuk clustering
    data_for_clustering = data[columns_for_clustering]

    # Tangani nilai kosong
    data_for_clustering = data_for_clustering.fillna(data_for_clustering.mean())

    # Buat linkage matrix
    linked = linkage(data_for_clustering, method='ward')

    # Visualisasi dendrogram
    plt.figure(figsize=(10, 7))
    dendrogram(linked, orientation='top', distance_sort='ascending', show_leaf_counts=True)
    plt.title('Dendrogram')
    plt.xlabel('Customer Index')
    plt.ylabel('Distance')

    # Simpan dendrogram sebagai gambar
    plt.savefig(filename)
    print(f'Dendrogram saved as {filename}')

if __name__ == "__main__":
    # Load dataset
    try:
        data = pd.read_csv('data/customer_segmentation.csv')
        print("Dataset loaded successfully.")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        exit()

    # Preprocess dataset
    try:
        data_processed = preprocess_data(data)
    except Exception as e:
        print(f"Error preprocessing dataset: {e}")
        exit()

    # Columns to use for clustering
    columns_for_clustering = ['Income', 'MntWines', 'MntFruits', 'MntMeatProducts']

    # Save dendrogram
    save_dendrogram(data_processed, columns_for_clustering)