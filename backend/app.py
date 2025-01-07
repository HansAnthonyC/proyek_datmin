from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical
from classification import train_random_forest, predict_random_forest, predict_knn
from classification_preprocess import preprocess_data_classification, education_map, marital_status_map

app = Flask(__name__)
CORS(app)

# Load dataset
try:
    data = pd.read_csv('data/customer_segmentation.csv')
    print("Dataset loaded successfully.")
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
        data_with_clusters = data.copy()

        if cluster_method.lower() == 'kmeans':
            result_kmeans = perform_kmeans(data_processed)
            data_with_clusters['Cluster'] = result_kmeans['labels']
            print(f"Cluster Labels (K-Means): {data_with_clusters['Cluster'].unique()}")  # Debugging

            cluster_descriptions = {
                0: "High Income, Low Spending",
                1: "Medium Income, Medium Spending",
                2: "Low Income, High Spending"
            }
            data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions).fillna("Cluster Not Defined")

        elif cluster_method.lower() == 'hierarchical':
            result_hierarchical = perform_hierarchical(data_processed)
            data_with_clusters['Cluster'] = result_hierarchical['labels']
            print(f"Cluster Labels (Hierarchical): {data_with_clusters['Cluster'].unique()}")  # Debugging

            cluster_descriptions = {
                1: "Low Income, High Spending",
                2: "Medium Income, Medium Spending",
                3: "High Income, Low Spending"
            }
            data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions).fillna("Cluster Not Defined")

        else:
            return jsonify({"error": "Invalid clustering method"}), 400

        relevant_columns = ['Year_Birth', 'Income', 'MntWines', 'MntFruits', 'Cluster', 'Cluster Description']
        data_to_display = data_with_clusters[relevant_columns].fillna("N/A")

        print("Sample Data to Send to Frontend:")  # Debugging
        print(data_to_display.head())  # Tampilkan contoh data yang dikirim ke frontend

        return jsonify({"table_data": data_to_display.to_dict(orient='records')})

    except Exception as e:
        print(f"Error during clustering: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/visualize', methods=['POST'])
def visualize():
    cluster_method = request.form.get('cluster_method', 'kmeans')
    n_clusters = int(request.form.get('n_clusters', 3))

    if cluster_method == 'kmeans':
        result = perform_kmeans(data, n_clusters=n_clusters)
    elif cluster_method == 'hierarchical':
        result = perform_hierarchical(data, n_clusters=n_clusters)
    else:
        return jsonify({"error": "Invalid clustering method"}), 400

    return jsonify({
        "clusters": data.assign(Cluster=result['labels']).to_dict(orient='records'),
        "linkageData": result.get('linkageData', [])
    })


features = [
    'Year_Birth', 'Income', 'Education', 'Marital_Status', 'Recency',
    'NumDealsPurchases', 'NumWebPurchases', 'NumStorePurchases', 'NumWebVisitsMonth', 'Complain'
]
target = 'Response'

# Preprocess dataset
data = preprocess_data_classification(data)
rf_model, scaler, accuracy, report = train_random_forest(data, features, target)
print(f"Model trained with random forest accuracy: {accuracy}")

@app.route('/classify/random_forest', methods=['POST'])
def classify_random_forest():
    input_data = request.json
    try:
        # Prediksi menggunakan fungsi dari classification.py
        prediction = predict_random_forest(rf_model, scaler, input_data, education_map, marital_status_map)
        return jsonify({"prediction": prediction})
    except Exception as e:
        return jsonify({"error": str(e)})


@app.route('/classify/knn', methods=['POST'])
def classify_knn():  # Change function name here to classify_knn
    input_data = request.json
    try:
        # Prediksi menggunakan fungsi dari classification.py
        prediction = predict_knn(rf_model, scaler, input_data, education_map, marital_status_map)
        return jsonify({"prediction": prediction})
    except Exception as e:
        return jsonify({"error": str(e)})

from flask import send_file

@app.route('/get_dendrogram', methods=['GET'])
def get_dendrogram():
    try:
        # Path ke file dendrogram
        filepath = 'static/dendrogram.png'
        return send_file(filepath, mimetype='image/png')
    except Exception as e:
        return jsonify({"error": f"Error retrieving dendrogram: {e}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
