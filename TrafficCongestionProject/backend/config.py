# DB_CONFIG = {
#     'host': 'localhost',
#     'database': 'traffic_db',
#     'user': 'sun',
#     'password': 'sun'  # CHANGE THIS TO YOUR MYSQL PASSWORD
# }

# MODEL_PATH = '../models/trained_models/final_model.pkl'
# METADATA_PATH = '../models/model_metadata.json'
# ENCODER_PATH = '../models/label_encoder.pkl'

# import mysql.connector

# DB_CONFIG = {
#     'host': 'localhost',
#     'database': 'traffic_congestion_db',
#     'user': 'sun',
#     'password': 'sun'
# }

# try:
#     conn = mysql.connector.connect(**DB_CONFIG)
#     cursor = conn.cursor()

#     cursor.execute("SHOW TABLES;")
#     print("Connected successfully. Tables:")

#     for table in cursor:
#         print(table)

#     cursor.close()
#     conn.close()

# except Exception as e:
#     print("Database connection failed:", e)

# MODEL_PATH = '../models/trained_models/final_model.pkl'
# METADATA_PATH = '../models/model_metadata.json'
# ENCODER_PATH = '../models/label_encoder.pkl'


# backend/config.py

DB_CONFIG = {
    'host': 'localhost',
    'database': 'traffic_congestion_db',
    'user': 'sun',
    'password': 'sun'
}

# MODEL_PATH = '../models/trained_models/final_model.pkl'
# METADATA_PATH = '../models/model_metadata.json'
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "trained_models",
    "final_model.pkl"
)

METADATA_PATH = os.path.join(
    BASE_DIR,
    "models",
    "model_metadata.json"
)

ENCODER_PATH = '../models/label_encoder.pkl'
