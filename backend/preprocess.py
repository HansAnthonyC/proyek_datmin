from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime

def preprocess_data(data):
    """
    Preprocess the dataset:
    1. Handle missing values for numerical and categorical columns separately
    2. Add Days_Customer column (days since customer registration)
    3. Normalize numerical columns
    """
    # 1. Convert Dt_Customer to Days_Customer
    if 'Dt_Customer' in data.columns:
        data['Dt_Customer'] = pd.to_datetime(data['Dt_Customer'], format='%d-%m-%Y')
        data['Days_Customer'] = (datetime.now() - data['Dt_Customer']).dt.days
    else:
        print("Warning: Dt_Customer column not found in dataset. Skipping Days_Customer calculation.")

    # 2. Convert categorical columns to numeric
    categorical_columns = data.select_dtypes(include=['object']).columns
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes

    # 3. Fill missing values in numeric columns
    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    imputer_numeric = SimpleImputer(strategy='mean')
    data[numerical_columns] = imputer_numeric.fit_transform(data[numerical_columns])

    # 4. Normalize numeric columns (except Income and Year_Birth)
    scaler = StandardScaler()
    columns_to_scale = [col for col in numerical_columns if col not in ['Income', 'Year_Birth']]
    data[columns_to_scale] = scaler.fit_transform(data[columns_to_scale])

    return data
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime

def preprocess_data(data):
    """
    Preprocess the dataset:
    1. Handle missing values for numerical and categorical columns separately
    2. Add Days_Customer column (days since customer registration)
    3. Normalize numerical columns
    """
    # 1. Convert Dt_Customer to Days_Customer
    if 'Dt_Customer' in data.columns:
        data['Dt_Customer'] = pd.to_datetime(data['Dt_Customer'], format='%d-%m-%Y')
        data['Days_Customer'] = (datetime.now() - data['Dt_Customer']).dt.days
    else:
        print("Warning: Dt_Customer column not found in dataset. Skipping Days_Customer calculation.")

    # 2. Convert categorical columns to numeric
    categorical_columns = data.select_dtypes(include=['object']).columns
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes

    # 3. Fill missing values in numeric columns
    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    imputer_numeric = SimpleImputer(strategy='mean')
    data[numerical_columns] = imputer_numeric.fit_transform(data[numerical_columns])

    # 4. Normalize numeric columns (except Income and Year_Birth)
    scaler = StandardScaler()
    columns_to_scale = [col for col in numerical_columns if col not in ['Income', 'Year_Birth']]
    data[columns_to_scale] = scaler.fit_transform(data[columns_to_scale])

    return data
