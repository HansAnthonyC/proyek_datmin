from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
import numpy as np

# Preprocessing dan pelatihan model
# Preprocessing dan pelatihan model
def train_random_forest(data, features, target):
    """
    Fungsi untuk melatih model Random Forest dan menampilkan data yang menghasilkan prediksi label 1.
    """
    # Pisahkan data menjadi X (fitur) dan y (target)
    X = data[features]
    y = data[target]

    # Split data menjadi data latih dan uji
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Normalisasi data
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train_scaled, y_train)

    # Evaluasi model
    y_pred = rf.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)

    # Identifikasi indeks di mana prediksi adalah 1
    indices_predicted_1 = [i for i, label in enumerate(y_pred) if label == 0]

    # Ambil data asli dari X_test dan y_test sesuai indeks
    data_predicted_1 = X_test.iloc[indices_predicted_1].copy()  # Data asli
    data_predicted_1['Actual_Label'] = y_test.iloc[indices_predicted_1].values  # Label asli
    data_predicted_1['Predicted_Label'] = 0  # Label prediksi

    # Tampilkan hasil
    print("Data di X_test yang menghasilkan Predicted Label = 1:")
    print(data_predicted_1)
    print("Distribusi Prediksi:", np.unique(y_pred, return_counts=True))

    return rf, scaler, accuracy, report



# Fungsi prediksi
def predict_random_forest(model, scaler, input_data, education_map, marital_status_map):
    try:
        # Mapping kategori input
        input_data['Education'] = education_map[input_data['Education']]
    except KeyError:
        raise ValueError(f"Education value '{input_data['Education']}' not recognized. Please check the input.")

    try:
        input_data['Marital_Status'] = marital_status_map[input_data['Marital_Status']]
    except KeyError:
        raise ValueError(f"Marital Status value '{input_data['Marital_Status']}' not recognized. Please check the input.")
    
    # Konversi ke DataFrame
    input_df = pd.DataFrame([input_data])
    input_scaled = scaler.transform(input_df)

    # Prediksi
    prediction = model.predict(input_scaled)
    return int(prediction[0])



def knn_classifier(data):
    # Define features (X) and target (y)
    features = ['Year_Birth', 'Income', 'Education', 'Marital_Status', 'Recency',
                'NumDealsPurchases', 'NumWebPurchases', 'NumStorePurchases', 
                'NumWebVisitsMonth', 'Complain']
    target = 'Response'

    X = data[features]
    y = data[target]

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train a KNN classifier
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train, y_train)

    # Evaluate the model
    predictions = knn.predict(X_test)
    report = classification_report(y_test, predictions, output_dict=True)

    return {"classification_report": report, "predictions": predictions.tolist()}


def predict_knn(model, scaler, input_data, education_map, marital_status_map):
    try:
        # Mapping kategori input
        input_data['Education'] = education_map[input_data['Education']]
    except KeyError:
        raise ValueError(f"Education value '{input_data['Education']}' not recognized. Please check the input.")
    
    try:
        input_data['Marital_Status'] = marital_status_map[input_data['Marital_Status']]
    except KeyError:
        raise ValueError(f"Marital Status value '{input_data['Marital_Status']}' not recognized. Please check the input.")
    
    # Konversi ke DataFrame
    input_df = pd.DataFrame([input_data])
    input_scaled = scaler.transform(input_df)

    # Prediksi
    prediction = model.predict(input_scaled)
    return int(prediction[0])
