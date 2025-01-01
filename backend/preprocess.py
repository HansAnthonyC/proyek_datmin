from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import pandas as pd

def preprocess_data(data):
    """
    Preprocess the dataset:
    1. Handle missing values for numerical and categorical columns separately
    2. Convert date column to numeric feature
    3. Normalize numerical columns
    """
    # 1. Mengonversi kolom string menjadi kategori numerik
    categorical_columns = data.select_dtypes(include=['object']).columns
    for col in categorical_columns:
        data[col] = data[col].astype('category').cat.codes  # Mengubah string ke angka

    # 2. Mengisi nilai yang hilang pada kolom numerik dengan mean
    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns
    imputer_numeric = SimpleImputer(strategy='mean')
    data[numerical_columns] = imputer_numeric.fit_transform(data[numerical_columns])

    # 3. Memproses kolom tanggal (Dt_Customer) menjadi fitur numerik
    if 'Dt_Customer' in data.columns:
        data['Days_Customer'] = (pd.to_datetime('today') - pd.to_datetime(data['Dt_Customer'])).dt.days
        data.drop(columns=['Dt_Customer'], inplace=True)  # Hapus kolom tanggal asli

    # 4. Normalisasi kolom numerik
    scaler = StandardScaler()
    numerical_columns = data.select_dtypes(include=['int64', 'float64']).columns  # Perbarui daftar numerik
    data[numerical_columns] = scaler.fit_transform(data[numerical_columns])

    return data
