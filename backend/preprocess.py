from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime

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

    # Fill missing values in categorical columns
    categorical_columns = data.select_dtypes(include=['object']).columns
    imputer_cat = SimpleImputer(strategy='most_frequent')
    data[categorical_columns] = imputer_cat.fit_transform(data[categorical_columns])

    # Make the education column as a category
    if 'education' in data.columns:
        data['education'] = data['education'].astype('category')
        data['education'] = data['education'].cat.codes

    # Normalize numeric columns (except Income and Year_Birth)
    scaler = StandardScaler()
    columns_to_scale = [col for col in numerical_columns if col not in ['Income', 'Year_Birth']]
    data[columns_to_scale] = scaler.fit_transform(data[columns_to_scale])

    return data