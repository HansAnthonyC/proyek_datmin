import pandas as pd
from sklearn.preprocessing import LabelEncoder
from scipy.stats import zscore

def preprocess_data(data):

    print(data.info())  # Memeriksa tipe data
    print(data.describe())  # Statistik deskriptif
    print(data.isnull().sum())  # Cek missing values

    data['Income'].fillna(data['Income'].median(), inplace=True)
    data['Dt_Customer'] = pd.to_datetime(data['Dt_Customer'], format='%d-%m-%Y')
    le_education = LabelEncoder()
    data['Education'] = le_education.fit_transform(data['Education'])
    le_marital = LabelEncoder()
    data['Marital_Status'] = le_marital.fit_transform(data['Marital_Status'])

    print("Marital_Status Encoding Mapping:")
    print(dict(zip(le_marital.classes_, le_marital.transform(le_marital.classes_))))

    print("\nEducation Encoding Mapping:")
    print(dict(zip(le_education.classes_, le_education.transform(le_education.classes_))))


    return data