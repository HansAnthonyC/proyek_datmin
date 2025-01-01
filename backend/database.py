import mysql.connector
from mysql.connector import Error
import pandas as pd

# Koneksi ke database
def connect_to_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",         # Default XAMPP
            user="root",              # Pengguna default di XAMPP
            password="",              # Tidak ada password untuk pengguna root di XAMPP secara default
            database="your_database_name"  # Nama database yang Anda buat di XAMPP
        )
        if connection.is_connected():
            print("Koneksi ke database berhasil!")
        return connection
    except Error as e:
        print(f"Error: {e}")
        return None

# Menyimpan data pelanggan ke database
def save_customer_data(data):
    connection = connect_to_db()
    if connection is not None:
        cursor = connection.cursor()
        
        # Menyimpan data pelanggan ke tabel
        for index, row in data.iterrows():
            query = """
                INSERT INTO customers (id, year_birth, income, mnt_wines, mnt_fruits, mnt_meat_products, num_web_purchases, num_catalog_purchases, response)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (row['ID'], row['Year_Birth'], row['Income'], row['MntWines'], row['MntFruits'], row['MntMeatProducts'], row['NumWebPurchases'], row['NumCatalogPurchases'], row['Response']))
        
        connection.commit()
        cursor.close()
        connection.close()
        print("Data pelanggan berhasil disimpan ke database.")
    else:
        print("Koneksi ke database gagal.")

# Mengambil data pelanggan dari database
def get_customer_data():
    connection = connect_to_db()
    if connection is not None:
        query = "SELECT * FROM customers;"
        data = pd.read_sql(query, connection)
        connection.close()
        return data
    else:
        print("Koneksi ke database gagal.")
        return None

# Mengupdate data pelanggan (misalnya hasil klaster)
def update_customer_cluster(id, cluster_label):
    connection = connect_to_db()
    if connection is not None:
        cursor = connection.cursor()
        
        query = "UPDATE customers SET cluster_label = %s WHERE id = %s"
        cursor.execute(query, (cluster_label, id))
        
        connection.commit()
        cursor.close()
        connection.close()
        print(f"Data klaster untuk pelanggan {id} berhasil diperbarui.")
    else:
        print("Koneksi ke database gagal.")
