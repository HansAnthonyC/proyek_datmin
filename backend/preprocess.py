from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime
import numpy as np
from scipy.stats import zscore

def preprocess_data(data):
    if 'Dt_Customer' in data.columns:
        data['Dt_Customer'] = pd.to_datetime(data['Dt_Customer'], format='%d-%m-%Y')
        data['Days_Customer'] = (datetime.now() - data['Dt_Customer']).dt.days

    # Log Income awal
    print("Kolom Income sebelum preprocessing:\n", data['Income'].head())

    categorical_columns = data.select_dtypes(include=['object']).columns
    categorical_columns = [col for col in categorical_columns if col != 'Income']  # Jangan ubah Income
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes

    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    imputer = SimpleImputer(strategy='mean')
    data[numerical_columns] = imputer.fit_transform(data[numerical_columns])

    # Normalize numeric columns (except Income and Year_Birth)
    scaler = StandardScaler()
    columns_to_scale = [col for col in numerical_columns if col not in ['Income', 'Year_Birth']]
    data[columns_to_scale] = scaler.fit_transform(data[columns_to_scale])

    # Replace outliers with median for each numerical column
    for col in numerical_columns:
        median_value = data[col].median()
        outlier_indices = np.abs(zscore(data[col])) > 3
        data[col] = np.where(outlier_indices, median_value, data[col])

    # Log Income akhir
    print("Kolom Income setelah preprocessing:\n", data['Income'].head())

    return data