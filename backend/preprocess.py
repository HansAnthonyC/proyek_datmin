from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd
from datetime import datetime
import numpy as np
from scipy.stats import zscore

def preprocess_data(data):

    categorical_columns = data.select_dtypes(include=['object']).columns
    categorical_columns = [col for col in categorical_columns if col != 'Income']
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes

    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    imputer = SimpleImputer(strategy='mean')
    data[numerical_columns] = imputer.fit_transform(data[numerical_columns])

    return data