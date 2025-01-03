from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical

app = Flask(__name__)
CORS(app)

try:
    data = pd.read_csv('data/customer_segmentation.csv')  # Path dataset
    print("Dataset loaded successfully:")
    print(data.head())  # Print dataset for debugging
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
        if cluster_method == 'kmeans':
            result = perform_kmeans(data_processed)
        elif cluster_method == 'hierarchical':
            result = perform_hierarchical(data_processed)
        else:
            return jsonify({"error": "Invalid method"}), 400

        # Add cluster column to the original data
        data_with_clusters = data.copy()
        data_with_clusters['Cluster'] = result['labels']

        # Generate profile for each cluster
        cluster_profiles = data_with_clusters.groupby('Cluster').mean().to_dict(orient='index')

        # Add human-readable cluster descriptions
        cluster_descriptions = {
            0: "High Income, Low Spending",
            1: "Medium Income, Medium Spending",
            2: "Low Income, High Spending"
        }
        data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions)

        # Select relevant columns
        relevant_columns = ['Year_Birth', 'Income', 'MntWines', 'MntFruits', 'Cluster Description']
        data_to_display = data_with_clusters[relevant_columns]

        # Convert to JSON
        table_data = data_to_display.to_dict(orient='records')
        return jsonify({"table_data": table_data, "cluster_profiles": cluster_profiles})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
