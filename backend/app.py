from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical, plot_dendrogram
from classification import random_forest_classifier, knn_classifier, recommend_target_market

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "http://127.0.0.1:8000"}})

try:
    data = pd.read_csv('data/customer_segmentation.csv')
    print("Dataset loaded successfully:")
    print(data.head())
    data_processed = preprocess_data(data)
except Exception as e:
    print(f"Error loading dataset: {e}")
    data_processed = None

@app.route('/')
def home():
    return "Customer Personality Analysis API"

@app.route('/segment', methods=['POST'])
def segment():
    if data_processed is None:
        return jsonify({"error": "Dataset not loaded"}), 500

    cluster_method = request.form.get('cluster_method')

    try:
        result_kmeans = perform_kmeans(data_processed)
        result_hierarchical = perform_hierarchical(data_processed)

        data_with_clusters = data.copy()
        data_with_clusters['KMeans Cluster'] = result_kmeans['labels']
        data_with_clusters['Hierarchical Cluster'] = result_hierarchical['labels']

        # Deskripsi klaster untuk K-Means
        kmeans_descriptions = {
            0: "High Income, Low Spending",
            1: "Medium Income, Medium Spending",
            2: "Low Income, High Spending"
        }
        data_with_clusters['KMeans Cluster Description'] = data_with_clusters['KMeans Cluster'].map(kmeans_descriptions)

        # Deskripsi klaster untuk Hierarchical
        hierarchical_descriptions = {
            1: "Group 1",
            2: "Group 2",
            3: "Group 3"
        }
        data_with_clusters['Hierarchical Cluster Description'] = data_with_clusters['Hierarchical Cluster'].map(hierarchical_descriptions)

        # Kolom yang relevan untuk tabel
        relevant_columns = [
            'Year_Birth', 'Income', 'MntWines', 'MntFruits',
            'KMeans Cluster', 'KMeans Cluster Description',
            'Hierarchical Cluster', 'Hierarchical Cluster Description'
        ]
        data_to_display = data_with_clusters[relevant_columns]

        # Handle NaN values
        data_to_display = data_to_display.fillna("N/A")  # Replace NaN with "N/A"
        table_data = data_to_display.to_dict(orient='records')

        return jsonify({"table_data": table_data})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/dendrogram', methods=['POST'])
def dendrogram():
    try:
        # Generate dendrogram and save as a file
        plot_dendrogram(data_processed)

        # Send the file to frontend
        return send_file('dendrogram.png', mimetype='image/png')
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
