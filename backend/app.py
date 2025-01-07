from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical
from classification import train_random_forest, predict_random_forest, predict_knn
from classification_preprocess import preprocess_data_classification, education_map, marital_status_map
import logging

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Enable logging
logging.basicConfig(level=logging.DEBUG)

# Load dataset
try:
    data = pd.read_csv('data/customer_segmentation.csv')
    logging.info("Dataset loaded successfully.")
    data_processed = preprocess_data(data)
except Exception as e:
    logging.error(f"Error loading dataset: {e}")
    data_processed = None


@app.route('/')
def home():
    return "Customer Personality Analysis API"


@app.route('/segment', methods=['POST'])
def segment():
    if data_processed is None:
        return jsonify({"error": "Dataset not loaded"}), 500

    cluster_method = request.form.get('cluster_method')
    logging.info(f"Segmentation requested with method: {cluster_method}")

    try:
        data_with_clusters = data.copy()

        if cluster_method.lower() == 'kmeans':
            result_kmeans = perform_kmeans(data_processed)
            data_with_clusters['Cluster'] = result_kmeans['labels']
            cluster_descriptions = {
                0: "High Income, Low Spending",
                1: "Medium Income, Medium Spending",
                2: "Low Income, High Spending"
            }
            data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions).fillna("Cluster Not Defined")

        elif cluster_method.lower() == 'hierarchical':
            result_hierarchical = perform_hierarchical(data_processed)
            data_with_clusters['Cluster'] = result_hierarchical['labels']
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

        return jsonify({"table_data": data_to_display.to_dict(orient='records')})

    except Exception as e:
        logging.error(f"Error during clustering: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/visualize', methods=['POST'])
def visualize():
    try:
        cluster_method = request.form.get('cluster_method', 'kmeans')
        n_clusters = int(request.form.get('n_clusters', 3))
        logging.info(f"Visualization requested with method: {cluster_method}, clusters: {n_clusters}")

        if cluster_method == 'kmeans':
            result = perform_kmeans(data_processed, n_clusters=n_clusters)
        elif cluster_method == 'hierarchical':
            result = perform_hierarchical(data_processed, n_clusters=n_clusters)
        else:
            return jsonify({"error": "Invalid clustering method"}), 400

        return jsonify({
            "clusters": data_processed.assign(Cluster=result['labels']).to_dict(orient='records'),
            "linkageData": result.get('linkageData', [])
        })

    except Exception as e:
        logging.error(f"Error during visualization: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/profile_segments', methods=['POST'])
def profile_segments():
    cluster_method = request.form.get('cluster_method', 'kmeans')
    logging.info(f"Profile segmentation requested with method: {cluster_method}")

    if data_processed is None:
        return jsonify({"error": "Dataset not loaded"}), 500

    try:
        if cluster_method.lower() == 'kmeans':
            result = perform_kmeans(data_processed)
        elif cluster_method.lower() == 'hierarchical':
            result = perform_hierarchical(data_processed)
        else:
            return jsonify({"error": "Invalid clustering method"}), 400

        data_with_clusters = data_processed.copy()
        data_with_clusters['Cluster'] = result['labels']

        # Generate profiles
        profiles = data_with_clusters.groupby('Cluster').agg({
            'Income': ['mean', 'median'],
            'Year_Birth': 'mean',
            'MntWines': 'mean',
            'MntFruits': 'mean',
            'MntMeatProducts': 'mean',
            'MntSweetProducts': 'mean',
            'MntGoldProds': 'mean',
            'AcceptedCmp1': 'mean',
            'AcceptedCmp2': 'mean',
            'AcceptedCmp3': 'mean',
            'AcceptedCmp4': 'mean',
            'AcceptedCmp5': 'mean',
            'Response': 'mean',
            'NumDealsPurchases': 'mean',
            'NumWebPurchases': 'mean',
            'NumStorePurchases': 'mean',
        }).reset_index().fillna(0)

        profiles.columns = ['_'.join(col).strip('_') for col in profiles.columns.values]
        profiles.rename(columns={'Cluster_': 'Cluster'}, inplace=True)

        return jsonify({"profiles": profiles.to_dict(orient='records')})

    except Exception as e:
        logging.error(f"Error during profile generation: {e}")
        return jsonify({"error": str(e)}), 500


features = [
    'Year_Birth', 'Income', 'Education', 'Marital_Status', 'Recency',
    'NumDealsPurchases', 'NumWebPurchases', 'NumStorePurchases', 'NumWebVisitsMonth', 'Complain'
]
target = 'Response'

# Preprocess dataset for classification
try:
    data_classification = preprocess_data_classification(data.copy())
    rf_model, scaler, accuracy, report = train_random_forest(data_classification, features, target)
    logging.info(f"Model trained with random forest accuracy: {accuracy}")
except Exception as e:
    logging.error(f"Error training classification model: {e}")
    rf_model, scaler = None, None


@app.route('/classify/random_forest', methods=['POST'])
def classify_random_forest():
    input_data = request.json
    try:
        prediction = predict_random_forest(rf_model, scaler, input_data, education_map, marital_status_map)
        return jsonify({"prediction": prediction})
    except Exception as e:
        logging.error(f"Error during random forest prediction: {e}")
        return jsonify({"error": str(e)})


@app.route('/classify/knn', methods=['POST'])
def classify_knn():
    input_data = request.json
    try:
        prediction = predict_knn(rf_model, scaler, input_data, education_map, marital_status_map)
        return jsonify({"prediction": prediction})
    except Exception as e:
        logging.error(f"Error during KNN prediction: {e}")
        return jsonify({"error": str(e)})


@app.route('/get_dendrogram', methods=['GET'])
def get_dendrogram():
    try:
        filepath = 'static/dendrogram.png'
        return send_file(filepath, mimetype='image/png')
    except Exception as e:
        logging.error(f"Error retrieving dendrogram: {e}")
        return jsonify({"error": f"Error retrieving dendrogram: {e}"}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5001)
