# """
# Database Manager
# Handles all MySQL database operations for the traffic prediction system
# """

# import mysql.connector
# from mysql.connector import Error
# from datetime import datetime
# import json
# from config import DB_CONFIG

# # ============================================
# # DATABASE CONNECTION
# # ============================================

# def get_connection():
#     """
#     Create and return a database connection
#     """
#     try:
#         connection = mysql.connector.connect(
#             host=DB_CONFIG['host'],
#             database=DB_CONFIG['database'],
#             user=DB_CONFIG['user'],
#             password=DB_CONFIG['password']
#         )
        
#         if connection.is_connected():
#             return connection
#     except Error as e:
#         print(f" Database connection error: {e}")
#         return None

# def close_connection(connection):
#     """
#     Close database connection
#     """
#     if connection and connection.is_connected():
#         connection.close()

# # ============================================
# # TRAFFIC DATA OPERATIONS
# # ============================================

# def insert_traffic_data(data):
#     """
#     Insert traffic data into database
    
#     Args:
#         data (dict): Traffic data containing date_time, weather, traffic_volume, etc.
    
#     Returns:
#         int: ID of inserted record or None if failed
#     """
#     connection = get_connection()
#     if not connection:
#         return None
    
#     try:
#         cursor = connection.cursor()
        
#         sql = """
#         INSERT INTO traffic_data 
#         (date_time, holiday, temp, rain_1h, snow_1h, clouds_all, 
#          weather_main, weather_description, traffic_volume)
#         VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
#         """
        
#         values = (
#             data.get('date_time'),
#             data.get('holiday', 'None'),
#             data.get('temp'),
#             data.get('rain_1h', 0),
#             data.get('snow_1h', 0),
#             data.get('clouds_all', 0),
#             data.get('weather_main', 'Clear'),
#             data.get('weather_description', 'clear sky'),
#             data.get('traffic_volume')
#         )
        
#         cursor.execute(sql, values)
#         connection.commit()
        
#         record_id = cursor.lastrowid
#         cursor.close()
#         close_connection(connection)
        
#         return record_id
        
#     except Error as e:
#         print(f" Error inserting traffic data: {e}")
#         return None

# def get_traffic_data(limit=100, order='DESC'):
#     """
#     Retrieve traffic data from database
    
#     Args:
#         limit (int): Number of records to retrieve
#         order (str): 'ASC' or 'DESC'
    
#     Returns:
#         list: List of traffic data records
#     """
#     connection = get_connection()
#     if not connection:
#         return []
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = f"""
#         SELECT id, date_time, holiday, temp, rain_1h, snow_1h, 
#                clouds_all, weather_main, weather_description, traffic_volume
#         FROM traffic_data
#         ORDER BY date_time {order}
#         LIMIT %s
#         """
        
#         cursor.execute(sql, (limit,))
#         results = cursor.fetchall()
        
#         cursor.close()
#         close_connection(connection)
        
#         return results
        
#     except Error as e:
#         print(f" Error retrieving traffic data: {e}")
#         return []

# def get_traffic_by_hour(hour):
#     """
#     Get average traffic for a specific hour
    
#     Args:
#         hour (int): Hour (0-23)
    
#     Returns:
#         dict: Average traffic statistics
#     """
#     connection = get_connection()
#     if not connection:
#         return None
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT 
#             HOUR(date_time) as hour,
#             ROUND(AVG(traffic_volume), 0) as avg_traffic,
#             ROUND(MIN(traffic_volume), 0) as min_traffic,
#             ROUND(MAX(traffic_volume), 0) as max_traffic,
#             COUNT(*) as record_count
#         FROM traffic_data
#         WHERE HOUR(date_time) = %s
#         GROUP BY HOUR(date_time)
#         """
        
#         cursor.execute(sql, (hour,))
#         result = cursor.fetchone()
        
#         cursor.close()
#         close_connection(connection)
        
#         return result
        
#     except Error as e:
#         print(f" Error getting hourly traffic: {e}")
#         return None

# def get_hourly_averages():
#     """
#     Get average traffic for all 24 hours
    
#     Returns:
#         list: Hourly averages
#     """
#     connection = get_connection()
#     if not connection:
#         return []
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT 
#             HOUR(date_time) as hour,
#             ROUND(AVG(traffic_volume), 0) as avg_traffic
#         FROM traffic_data
#         GROUP BY HOUR(date_time)
#         ORDER BY hour
#         """
        
#         cursor.execute(sql)
#         results = cursor.fetchall()
        
#         cursor.close()
#         close_connection(connection)
        
#         return results
        
#     except Error as e:
#         print(f" Error getting hourly averages: {e}")
#         return []

# # ============================================
# # PREDICTION OPERATIONS
# # ============================================

# def insert_prediction(prediction_data):
#     """
#     Insert prediction into database
    
#     Args:
#         prediction_data (dict): Prediction details
    
#     Returns:
#         int: ID of inserted prediction or None if failed
#     """
#     connection = get_connection()
#     if not connection:
#         return None
    
#     try:
#         cursor = connection.cursor()
        
#         sql = """
#         INSERT INTO predictions 
#         (prediction_date, predicted_traffic, actual_traffic, 
#          congestion_level, model_used, confidence_score, features_json)
#         VALUES (%s, %s, %s, %s, %s, %s, %s)
#         """
        
#         values = (
#             prediction_data.get('prediction_date'),
#             prediction_data.get('predicted_traffic'),
#             prediction_data.get('actual_traffic'),
#             prediction_data.get('congestion_level'),
#             prediction_data.get('model_used'),
#             prediction_data.get('confidence_score', 0.0),
#             json.dumps(prediction_data.get('features', {}))
#         )
        
#         cursor.execute(sql, values)
#         connection.commit()
        
#         prediction_id = cursor.lastrowid
#         cursor.close()
#         close_connection(connection)
        
#         print(f"✅ Prediction saved with ID: {prediction_id}")
#         return prediction_id
        
#     except Error as e:
#         print(f" Error inserting prediction: {e}")
#         return None

# def get_predictions(limit=100):
#     """
#     Retrieve recent predictions
    
#     Args:
#         limit (int): Number of predictions to retrieve
    
#     Returns:
#         list: List of predictions
#     """
#     connection = get_connection()
#     if not connection:
#         return []
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT id, prediction_date, predicted_traffic, actual_traffic,
#                congestion_level, model_used, confidence_score, created_at
#         FROM predictions
#         ORDER BY created_at DESC
#         LIMIT %s
#         """
        
#         cursor.execute(sql, (limit,))
#         results = cursor.fetchall()
        
#         # Convert datetime to string
#         for result in results:
#             if result.get('prediction_date'):
#                 result['prediction_date'] = result['prediction_date'].strftime('%Y-%m-%d %H:%M:%S')
#             if result.get('created_at'):
#                 result['created_at'] = result['created_at'].strftime('%Y-%m-%d %H:%M:%S')
        
#         cursor.close()
#         close_connection(connection)
        
#         return results
        
#     except Error as e:
#         print(f" Error retrieving predictions: {e}")
#         return []

# def update_prediction_actual(prediction_id, actual_traffic):
#     """
#     Update prediction with actual traffic value
    
#     Args:
#         prediction_id (int): ID of prediction
#         actual_traffic (int): Actual traffic value
    
#     Returns:
#         bool: True if successful
#     """
#     connection = get_connection()
#     if not connection:
#         return False
    
#     try:
#         cursor = connection.cursor()
        
#         sql = """
#         UPDATE predictions
#         SET actual_traffic = %s
#         WHERE id = %s
#         """
        
#         cursor.execute(sql, (actual_traffic, prediction_id))
#         connection.commit()
        
#         cursor.close()
#         close_connection(connection)
        
#         return True
        
#     except Error as e:
#         print(f" Error updating prediction: {e}")
#         return False

# # ============================================
# # ANALYTICS & STATISTICS
# # ============================================

# def get_statistics():
#     """
#     Get overall traffic statistics
    
#     Returns:
#         dict: Statistics summary
#     """
#     connection = get_connection()
#     if not connection:
#         return {}
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT 
#             COUNT(*) as total_records,
#             ROUND(AVG(traffic_volume), 0) as avg_traffic,
#             ROUND(MIN(traffic_volume), 0) as min_traffic,
#             ROUND(MAX(traffic_volume), 0) as max_traffic,
#             ROUND(STDDEV(traffic_volume), 0) as std_dev,
#             MIN(date_time) as earliest_date,
#             MAX(date_time) as latest_date
#         FROM traffic_data
#         """
        
#         cursor.execute(sql)
#         result = cursor.fetchone()
        
#         # Convert dates to strings
#         if result.get('earliest_date'):
#             result['earliest_date'] = result['earliest_date'].strftime('%Y-%m-%d')
#         if result.get('latest_date'):
#             result['latest_date'] = result['latest_date'].strftime('%Y-%m-%d')
        
#         cursor.close()
#         close_connection(connection)
        
#         return result
        
#     except Error as e:
#         print(f"❌ Error getting statistics: {e}")
#         return {}

# def get_congestion_distribution():
#     """
#     Get distribution of congestion levels
    
#     Returns:
#         list: Congestion level counts
#     """
#     connection = get_connection()
#     if not connection:
#         return []
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT 
#             CASE 
#                 WHEN traffic_volume < 2000 THEN 'Low'
#                 WHEN traffic_volume < 4000 THEN 'Medium'
#                 ELSE 'High'
#             END as congestion_level,
#             COUNT(*) as count,
#             ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM traffic_data), 2) as percentage
#         FROM traffic_data
#         GROUP BY congestion_level
#         ORDER BY count DESC
#         """
        
#         cursor.execute(sql)
#         results = cursor.fetchall()
        
#         cursor.close()
#         close_connection(connection)
        
#         return results
        
#     except Error as e:
#         print(f" Error getting congestion distribution: {e}")
#         return []

# def get_weather_impact():
#     """
#     Get traffic averages by weather condition
    
#     Returns:
#         list: Weather impact data
#     """
#     connection = get_connection()
#     if not connection:
#         return []
    
#     try:
#         cursor = connection.cursor(dictionary=True)
        
#         sql = """
#         SELECT 
#             weather_main,
#             ROUND(AVG(traffic_volume), 0) as avg_traffic,
#             COUNT(*) as occurrences
#         FROM traffic_data
#         GROUP BY weather_main
#         ORDER BY avg_traffic DESC
#         """
        
#         cursor.execute(sql)
#         results = cursor.fetchall()
        
#         cursor.close()
#         close_connection(connection)
        
#         return results
        
#     except Error as e:
#         print(f" Error getting weather impact: {e}")
#         return []

# # ============================================
# # SYSTEM LOGS
# # ============================================

# def log_system_event(log_type, message, details=None):
#     """
#     Log system event to database
    
#     Args:
#         log_type (str): Type of log (INFO, ERROR, WARNING)
#         message (str): Log message
#         details (dict): Additional details
    
#     Returns:
#         bool: True if successful
#     """
#     connection = get_connection()
#     if not connection:
#         return False
    
#     try:
#         cursor = connection.cursor()
        
#         sql = """
#         INSERT INTO system_logs (log_type, message, details)
#         VALUES (%s, %s, %s)
#         """
        
#         values = (
#             log_type,
#             message,
#             json.dumps(details) if details else None
#         )
        
#         cursor.execute(sql, values)
#         connection.commit()
        
#         cursor.close()
#         close_connection(connection)
        
#         return True
        
#     except Error as e:
#         print(f" Error logging event: {e}")
#         return False

# # ============================================
# # DATABASE HEALTH CHECK
# # ============================================

# def test_connection():
#     """
#     Test database connection
    
#     Returns:
#         dict: Connection status
#     """
#     connection = get_connection()
    
#     if connection:
#         try:
#             cursor = connection.cursor()
#             cursor.execute("SELECT 1")
#             cursor.fetchone()
#             cursor.close()
#             close_connection(connection)
            
#             return {
#                 'status': 'success',
#                 'message': 'Database connection successful',
#                 'connected': True
#             }
#         except Error as e:
#             return {
#                 'status': 'error',
#                 'message': f'Database error: {str(e)}',
#                 'connected': False
#             }
#     else:
#         return {
#             'status': 'error',
#             'message': 'Could not connect to database',
#             'connected': False
#         }

# # ============================================
# # INITIALIZATION
# # ============================================

# if __name__ == '__main__':
#     print("="*60)
#     print("DATABASE MANAGER TEST")
#     print("="*60)
    
#     # Test connection
#     result = test_connection()
#     print(f"\nConnection Test: {result['message']}")
    
#     # Test statistics
#     if result['connected']:
#         stats = get_statistics()
#         print(f"\n Statistics:")
#         print(f"   Total Records: {stats.get('total_records', 0):,}")
#         print(f"   Average Traffic: {stats.get('avg_traffic', 0):,} vehicles/hour")
#         print(f"   Date Range: {stats.get('earliest_date')} to {stats.get('latest_date')}")

#         # backend/db_manager.py

# import mysql.connector
# from mysql.connector import Error
# from config import DB_CONFIG


# def get_connection():
#     """
#     Create and return a database connection
#     """
#     try:
#         connection = mysql.connector.connect(**DB_CONFIG)
#         if connection.is_connected():
#             return connection
#     except Error as e:
#         print("❌ Database connection error:", e)
#         return None


# # ---------------- TEST CONNECTION ----------------
# if __name__ == "__main__":
#     print("=" * 60)
#     print("DATABASE MANAGER TEST")
#     print("=" * 60)

#     conn = get_connection()

#     if conn:
#         cursor = conn.cursor()
#         cursor.execute("SHOW TABLES;")

#         print("✅ Connection Test: Database connection successful")
#         print("\nTables:")

#         for table in cursor:
#             print(" -", table[0])

#         cursor.close()
#         conn.close()
#     else:
#         print("❌ Connection Test: Could not connect to database")

# backend/db_manager.py

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    """
    Create and return a database connection
    """
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            database=DB_CONFIG['database'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("❌ Database connection error:", e)
    return None


def test_connection():
    """
    Test database connection
    """
    conn = get_connection()
    if conn:
        conn.close()
        return {"connected": True, "message": "Database connection successful"}
    return {"connected": False, "message": "Could not connect to database"}


def get_statistics():
    """
    Get basic traffic statistics
    """
    conn = get_connection()
    stats = {
        "total_records": 0,
        "avg_traffic": 0,
        "earliest_date": None,
        "latest_date": None
    }

    if not conn:
        return stats

    try:
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT 
                COUNT(*) AS total_records,
                AVG(traffic_volume) AS avg_traffic,
                MIN(date_time) AS earliest_date,
                MAX(date_time) AS latest_date
            FROM traffic_data
        """)
        result = cursor.fetchone()

        if result:
            stats["total_records"] = result["total_records"] or 0
            stats["avg_traffic"] = int(result["avg_traffic"]) if result["avg_traffic"] is not None else 0
            stats["earliest_date"] = result["earliest_date"]
            stats["latest_date"] = result["latest_date"]

        cursor.close()
        conn.close()

    except Error as e:
        print("❌ Error fetching statistics:", e)

    return stats


# ============================================================
# MAIN TEST BLOCK
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("DATABASE MANAGER TEST")
    print("=" * 60)

    # Test connection
    result = test_connection()
    print(f"\nConnection Test: {result['message']}")

    # Test statistics
    if result["connected"]:
        stats = get_statistics()

        print("\n Statistics:")
        print(f"   Total Records: {stats['total_records']:,}")
        print(f"   Average Traffic: {stats['avg_traffic']:,} vehicles/hour")
        print(f"   Date Range: {stats['earliest_date']} to {stats['latest_date']}")
