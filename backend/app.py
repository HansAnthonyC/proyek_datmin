from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical

# Inisialisasi Flask dan CORS
app = Flask(__name__)
CORS(app)

# Load data awal dan preprocess
try:
    data = pd.read_csv('data/customer_segmentation.csv')  # Pastikan path dataset benar
    data_processed = preprocess_data(data)  # Data sudah di-preprocess
except Exception as e:
    print(f"Error loading dataset: {e}")
    data_processed = None

@app.route('/')
def home():
    return "Customer Personality Analysis API"

@app.route('/segment', methods=['POST'])
def segment():
    print("Request received at /segment")

    # Periksa apakah dataset telah dimuat
    if data_processed is None:
        return jsonify({"error": "Dataset not loaded"}), 500

    # Ambil metode klaster dari request
    cluster_method = request.form.get('cluster_method')
    print(f"Cluster method received: {cluster_method}")

    # Proses klasterisasi dengan error handling
    try:
        if cluster_method == 'kmeans':
            result = perform_kmeans(data_processed)
        elif cluster_method == 'hierarchical':
            result = perform_hierarchical(data_processed)
        else:
            result = {"error": "Invalid method"}
    except Exception as e:
        print(f"Error during clustering: {e}")
        return jsonify({"error": str(e)}), 500

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
