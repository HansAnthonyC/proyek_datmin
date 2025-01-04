from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import pandas as pd
from preprocess import preprocess_data
from clustering import perform_kmeans, perform_hierarchical, plot_dendrogram


app = Flask(__name__)
CORS(app)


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
       data_with_clusters = data.copy()


       if cluster_method.lower() == 'kmeans':
           result_kmeans = perform_kmeans(data_processed)
           data_with_clusters['Cluster'] = result_kmeans['labels']
           cluster_descriptions = {
               0: "High Income, Low Spending",
               1: "Medium Income, Medium Spending",
               2: "Low Income, High Spending"
           }
           data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions)


       elif cluster_method.lower() == 'hierarchical':
           result_hierarchical = perform_hierarchical(data_processed)
           data_with_clusters['Cluster'] = result_hierarchical['labels']
           cluster_descriptions = {
               1: "Low Income, High Spending",
               2: "Medium Income, Medium Spending",
               3: "High Income, Low Spending"
           }
           data_with_clusters['Cluster Description'] = data_with_clusters['Cluster'].map(cluster_descriptions)


       else:
           return jsonify({"error": "Invalid clustering method"}), 400


       relevant_columns = [
           'Year_Birth', 'Income', 'MntWines', 'MntFruits', 'Cluster', 'Cluster Description'
       ]
       data_to_display = data_with_clusters[relevant_columns]
       data_to_display = data_to_display.fillna("N/A")  # Replace NaN with "N/A"
       table_data = data_to_display.to_dict(orient='records')


       return jsonify({"table_data": table_data})


   except Exception as e:
       print(f"Error: {e}")
       return jsonify({"error": str(e)}), 500


@app.route('/dendrogram', methods=['POST'])
def dendrogram():
   try:
       plot_dendrogram(data_processed)
       return send_file('dendrogram.png', mimetype='image/png')
   except Exception as e:
       print(f"Error: {e}")
       return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
   app.run(debug=True)