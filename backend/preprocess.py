from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime
import numpy as np
from scipy.stats import zscore

def preprocess_data(data):
    # Convert Dt_Customer to Days_Customer
    if 'Dt_Customer' in data.columns:
        data['Dt_Customer'] = pd.to_datetime(data['Dt_Customer'], format='%d-%m-%Y')
        data['Days_Customer'] = (datetime.now() - data['Dt_Customer']).dt.days
    else:
        print("Warning: Dt_Customer column not found in dataset. Skipping Days_Customer calculation.")

    # Convert categorical columns to numeric
    categorical_columns = data.select_dtypes(include=['object']).columns
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes

    # Fill missing values in numeric columns
    imputer = SimpleImputer(strategy='mean')
    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    data[numerical_columns] = imputer.fit_transform(data[numerical_columns])

    # Normalize numeric columns (except Income and Year_Birth)
    scaler = StandardScaler()
    columns_to_scale = [col for col in numerical_columns if col not in ['Income', 'Year_Birth']]
    data[columns_to_scale] = scaler.fit_transform(data[columns_to_scale])

    # Replace outliers with median for each numerical column
    for col in numerical_columns:
        median_value = data[col].median()  # Calculate the median for the column
        # Find outliers using condition
        outlier_indices = np.abs(zscore(data[col])) > 3  # Outliers are defined by Z-score > 3
        data[col] = np.where(outlier_indices, median_value, data[col])  # Replace outliers with median

    return data