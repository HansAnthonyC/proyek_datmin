from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd

# Mapping kategori
education_map = {'Basic': 0, '2n Cycle': 1, 'Graduation': 2, 'Master': 3, 'PhD': 4}
marital_status_map = {'Single': 0, 'Together': 1, 'Married': 2, 'Divorced': 3, 'Widow': 4}

def preprocess_data_classification(data, normalize=True):
    """
    Preprocessing data untuk klasifikasi:
    - Menangani nilai hilang (missing values)
    - Melakukan mapping kategori menjadi angka
    - Menormalisasi kolom numerik

    Args:
        data (pd.DataFrame): Data yang akan diproses.
        normalize (bool): Apakah kolom numerik akan dinormalisasi.

    Returns:
        pd.DataFrame: Data yang telah diproses.
    """
    # Tangani nilai hilang untuk kolom numerik
    numeric_cols = data.select_dtypes(include=['float64', 'int64']).columns
    categorical_cols = data.select_dtypes(include=['object']).columns

    imputer_numeric = SimpleImputer(strategy='mean')
    data[numeric_cols] = imputer_numeric.fit_transform(data[numeric_cols])

    # Tangani nilai hilang untuk kolom kategorikal
    for col in categorical_cols:
        mode_value = data[col].mode()
        if not mode_value.empty:
            data[col] = data[col].fillna(mode_value.iloc[0])
        else:
            data[col] = data[col].fillna("Unknown")

    # Mapping kategori
    if 'Education' in data.columns:
        data['Education'] = data['Education'].map(education_map).fillna(-1)
    if 'Marital_Status' in data.columns:
        data['Marital_Status'] = data['Marital_Status'].map(marital_status_map).fillna(-1)

    # Normalisasi kolom numerik
    if normalize:
        scaler = StandardScaler()
        data[numeric_cols] = scaler.fit_transform(data[numeric_cols])

    # Pastikan kolom 'Response' hanya memiliki nilai 0 atau 1
    if 'Response' in data.columns:
        data['Response'] = data['Response'].fillna(0).astype(int)  # Ganti null dengan 0

    return data
