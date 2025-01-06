import pandas as pd
from clustering import perform_kmeans, get_cluster_summary

# Membaca dataset
df = pd.read_csv('data/customer_segmentation.csv')

# Menjalankan K-Means dan menampilkan summary
result = perform_kmeans(df)
summary = get_cluster_summary(df)
print(summary)