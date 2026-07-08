# import numpy as np
# from datetime import datetime

# def get_congestion_level(traffic_volume):
#     if traffic_volume < 2000:
#         return "Low"
#     elif traffic_volume < 4000:
#         return "Medium"
#     else:
#         return "High"

# def prepare_features(input_data, feature_list):
#     dt = datetime.strptime(input_data['date_time'], '%Y-%m-%d %H:%M:%S')
    
#     hour = dt.hour
#     day_of_week = dt.weekday()
#     month = dt.month
#     is_weekend = 1 if day_of_week >= 5 else 0
#     is_rush_hour = 1 if (7 <= hour <= 9) or (16 <= hour <= 19) else 0
    
#     hour_sin = np.sin(2 * np.pi * hour / 24)
#     hour_cos = np.cos(2 * np.pi * hour / 24)
#     day_sin = np.sin(2 * np.pi * day_of_week / 7)
#     day_cos = np.cos(2 * np.pi * day_of_week / 7)
#     month_sin = np.sin(2 * np.pi * month / 12)
#     month_cos = np.cos(2 * np.pi * month / 12)
    
#     features = {
#         'hour': hour,
#         'day_of_week': day_of_week,
#         'month': month,
#         'is_weekend': is_weekend,
#         'is_rush_hour': is_rush_hour,
#         'hour_sin': hour_sin,
#         'hour_cos': hour_cos,
#         'day_sin': day_sin,
#         'day_cos': day_cos,
#         'month_sin': month_sin,
#         'month_cos': month_cos,
#         'traffic_lag_1h': input_data.get('traffic_lag_1h', 3000),
#         'traffic_lag_2h': input_data.get('traffic_lag_2h', 3000),
#         'traffic_lag_3h': input_data.get('traffic_lag_3h', 3000),
#         'traffic_lag_24h': input_data.get('traffic_lag_24h', 3000),
#         'traffic_rolling_mean_3h': input_data.get('traffic_rolling_mean_3h', 3000),
#         'traffic_rolling_mean_6h': input_data.get('traffic_rolling_mean_6h', 3000),
#         'traffic_rolling_std_3h': input_data.get('traffic_rolling_std_3h', 500),
#         'temp_celsius': input_data.get('temp_celsius', 15),
#         'weather_main_encoded': input_data.get('weather_main_encoded', 0),
#         'bad_weather': input_data.get('bad_weather', 0),
#         'clouds_all': input_data.get('clouds_all', 50)
#     }
    
#     feature_array = [features[f] for f in feature_list]
#     return np.array(feature_array).reshape(1, -1)
# =========================================
import pandas as pd
import numpy as np
from datetime import datetime

# ---------------- DATETIME PARSER ----------------
# def parse_datetime(dt_str):
#     """
#     Handles both:
#     - HTML datetime-local format: YYYY-MM-DDTHH:MM
#     - Normal format: YYYY-MM-DD HH:MM:SS
#     """
#     try:
#         if "T" in dt_str:
#             return datetime.strptime(dt_str, "%Y-%m-%dT%H:%M")
#         else:
#             return datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
#     except Exception as e:
#         raise ValueError(f"Invalid datetime format: {dt_str}")


# # # ---------------- FEATURE PREPARATION ----------------
# # def prepare_features(data, feature_cols):
# #     """
# #     Convert incoming JSON data into model-ready features
# #     """

# #     dt = parse_datetime(data["date_time"])

# #     hour = dt.hour
# #     day_of_week = dt.weekday()
# #     month = dt.month
# #     is_weekend = 1 if day_of_week >= 5 else 0

# #     hour_sin = np.sin(2 * np.pi * hour / 24)
# #     hour_cos = np.cos(2 * np.pi * hour / 24)
# #     day_sin = np.sin(2 * np.pi * day_of_week / 7)
# #     day_cos = np.cos(2 * np.pi * day_of_week / 7)
# #     month_sin = np.sin(2 * np.pi * month / 12)
# #     month_cos = np.cos(2 * np.pi * month / 12)

# #     is_rush_hour = 1 if (7 <= hour <= 9 or 16 <= hour <= 19) else 0

# #     temp_celsius = float(data["temp"])
# #     clouds_all = int(data["clouds_all"])

# #     weather_main = data.get("weather_main", "Clear")
# #     bad_weather = 1 if weather_main.lower() in ["rain", "snow"] else 0

# #     # Lag features (dummy values for real-time prediction)
# #     traffic_lag_1h = 3000
# #     traffic_lag_2h = 3000
# #     traffic_lag_3h = 3000
# #     traffic_lag_24h = 3000

# #     traffic_rolling_mean_3h = 3000
# #     traffic_rolling_mean_6h = 3000
# #     traffic_rolling_std_3h = 500

# #     # Weather encoding (must match training logic)
# #     weather_encoding = {
# #         "Clear": 0,
# #         "Clouds": 1,
# #         "Rain": 2,
# #         "Snow": 3
# #     }
# #     weather_main_encoded = weather_encoding.get(weather_main, 0)

# #     feature_dict = {
# #         "hour": hour,
# #         "day_of_week": day_of_week,
# #         "month": month,
# #         "is_weekend": is_weekend,
# #         "is_rush_hour": is_rush_hour,
# #         "hour_sin": hour_sin,
# #         "hour_cos": hour_cos,
# #         "day_sin": day_sin,
# #         "day_cos": day_cos,
# #         "month_sin": month_sin,
# #         "month_cos": month_cos,
# #         "traffic_lag_1h": traffic_lag_1h,
# #         "traffic_lag_2h": traffic_lag_2h,
# #         "traffic_lag_3h": traffic_lag_3h,
# #         "traffic_lag_24h": traffic_lag_24h,
# #         "traffic_rolling_mean_3h": traffic_rolling_mean_3h,
# #         "traffic_rolling_mean_6h": traffic_rolling_mean_6h,
# #         "traffic_rolling_std_3h": traffic_rolling_std_3h,
# #         "temp_celsius": temp_celsius,
# #         "weather_main_encoded": weather_main_encoded,
# #         "bad_weather": bad_weather,
# #         "clouds_all": clouds_all
# #     }

# #     df = pd.DataFrame([feature_dict])
# #     return df[feature_cols]


# # # ---------------- CONGESTION LEVEL ----------------
# # def get_congestion_level(traffic):
# #     if traffic < 1500:
# #         return "Low"
# #     elif traffic < 3500:
# #         return "Medium"
# #     else:
# #         return "High"


# import numpy as np
# from datetime import datetime


# def prepare_features(data, feature_list):
#     """
#     Prepare model input features from frontend data
#     """

#     # ----------------------------
#     # Parse date & time
#     # ----------------------------
#     dt = datetime.strptime(data["date_time"], "%Y-%m-%d %H:%M:%S")

#     hour = dt.hour
#     day_of_week = dt.weekday()        # Monday = 0
#     month = dt.month
#     is_weekend = 1 if day_of_week >= 5 else 0
#     is_rush_hour = 1 if (7 <= hour <= 9 or 16 <= hour <= 19) else 0

#     # ----------------------------
#     # Weather & environment
#     # ----------------------------
#     temp_celsius = data.get("temp", 0)
#     clouds_all = data.get("clouds_all", 0)
#     bad_weather = 1 if data.get("weather") in ["Rain", "Snow"] else 0

#     # ----------------------------
#     # Feature dictionary
#     # ----------------------------
#     features = {
#         "hour": hour,
#         "day_of_week": day_of_week,
#         "month": month,
#         "is_weekend": is_weekend,
#         "is_rush_hour": is_rush_hour,
#         "temp_celsius": temp_celsius,
#         "clouds_all": clouds_all,
#         "bad_weather": bad_weather,

#         # Cyclical features
#         "hour_sin": np.sin(2 * np.pi * hour / 24),
#         "hour_cos": np.cos(2 * np.pi * hour / 24),
#         "day_sin": np.sin(2 * np.pi * day_of_week / 7),
#         "day_cos": np.cos(2 * np.pi * day_of_week / 7),
#         "month_sin": np.sin(2 * np.pi * month / 12),
#         "month_cos": np.cos(2 * np.pi * month / 12),
#     }

#     # ----------------------------
#     # Arrange features in training order
#     # ----------------------------
#     final_features = []
#     for col in feature_list:
#         final_features.append(features.get(col, 0))

#     return np.array(final_features).reshape(1, -1)


# # def get_congestion_level(traffic_volume):
# #     """
# #     Convert traffic number to congestion level
# #     """
# #     if traffic_volume < 2000:
# #         return "Low"
# #     elif traffic_volume < 4000:
# #         return "Medium"
# #     else:
# #         return "High"

# def get_congestion_level(traffic):
#     # FIX: prevent negative traffic
#     traffic = max(0, int(traffic))

#     if traffic < 1500:
#         return "Low"
#     elif traffic < 3500:
#         return "Medium"
#     else:
#         return "High"

# import numpy as np
# import pandas as pd
# from datetime import datetime


# def prepare_features(data, feature_list):
#     dt = datetime.fromisoformat(data["date_time"])

#     # Base realistic traffic estimate
#     base_traffic = 1500

#     hour = dt.hour
#     if 7 <= hour <= 9 or 16 <= hour <= 19:
#         base_traffic = 3500
#     elif 0 <= hour <= 5:
#         base_traffic = 700

#     features = {
#         "hour": hour,
#         "day_of_week": dt.weekday(),
#         "month": dt.month,
#         "is_weekend": int(dt.weekday() >= 5),
#         "is_rush_hour": int((7 <= hour <= 9) or (16 <= hour <= 19)),

#         "hour_sin": np.sin(2 * np.pi * hour / 24),
#         "hour_cos": np.cos(2 * np.pi * hour / 24),
#         "day_sin": np.sin(2 * np.pi * dt.weekday() / 7),
#         "day_cos": np.cos(2 * np.pi * dt.weekday() / 7),
#         "month_sin": np.sin(2 * np.pi * dt.month / 12),
#         "month_cos": np.cos(2 * np.pi * dt.month / 12),

#         # 🔥 DYNAMIC lag values (NOT CONSTANT)
#         "traffic_lag_1h": base_traffic,
#         "traffic_lag_2h": base_traffic * 0.95,
#         "traffic_lag_3h": base_traffic * 0.9,
#         "traffic_lag_24h": base_traffic * 0.85,

#         "traffic_rolling_mean_3h": base_traffic,
#         "traffic_rolling_mean_6h": base_traffic * 0.97,
#         "traffic_rolling_std_3h": 300,

#         "temp_celsius": data.get("temp", 25),
#         "weather_main_encoded": 1,
#         "bad_weather": 1 if data.get("weather", "").lower() in ["rain", "snow"] else 0,
#         "clouds_all": data.get("clouds_all", 50)
#     }

#     row = [features[col] for col in feature_list]
#     return pd.DataFrame([row], columns=feature_list)


# def get_congestion_level(traffic):
#     traffic = max(0, int(traffic))

#     if traffic < 1500:
#         return "Low"
#     elif traffic < 3500:
#         return "Medium"
#     else:
#         return "High"

# from datetime import datetime
# import numpy as np
# import pandas as pd


# def prepare_features(data, feature_list):

#     raw_dt = data["date_time"]

#     # 🔥 SAFE date parsing (handles both formats)
#     try:
#         dt = datetime.fromisoformat(raw_dt)
#     except ValueError:
#         dt = datetime.strptime(raw_dt, "%d-%m-%Y %H:%M")

#     hour = dt.hour
#     day = dt.weekday()
#     month = dt.month

#     # Base traffic logic (VERY IMPORTANT)
#     if 7 <= hour <= 9 or 16 <= hour <= 19:
#         base_traffic = 4000
#     elif 0 <= hour <= 5:
#         base_traffic = 800
#     else:
#         base_traffic = 2000

#     features = {
#         "hour": hour,
#         "day_of_week": day,
#         "month": month,
#         "is_weekend": int(day >= 5),
#         "is_rush_hour": int((7 <= hour <= 9) or (16 <= hour <= 19)),

#         "hour_sin": np.sin(2 * np.pi * hour / 24),
#         "hour_cos": np.cos(2 * np.pi * hour / 24),
#         "day_sin": np.sin(2 * np.pi * day / 7),
#         "day_cos": np.cos(2 * np.pi * day / 7),
#         "month_sin": np.sin(2 * np.pi * month / 12),
#         "month_cos": np.cos(2 * np.pi * month / 12),

#         # 🔥 realistic dynamic lags
#         "traffic_lag_1h": base_traffic,
#         "traffic_lag_2h": base_traffic * 0.95,
#         "traffic_lag_3h": base_traffic * 0.9,
#         "traffic_lag_24h": base_traffic * 0.85,

#         "traffic_rolling_mean_3h": base_traffic,
#         "traffic_rolling_mean_6h": base_traffic * 0.97,
#         "traffic_rolling_std_3h": 300,

#         "temp_celsius": data.get("temp", 25),
#         "weather_main_encoded": 1,
#         "bad_weather": 1 if data.get("weather", "").lower() in ["rain", "snow"] else 0,
#         "clouds_all": data.get("clouds_all", 50)
#     }

#     row = [features[col] for col in feature_list]
#     return pd.DataFrame([row], columns=feature_list)


# def get_congestion_level(traffic):
#     traffic = max(0, int(traffic))

#     if traffic < 1500:
#         return "Low"
#     elif traffic < 3500:
#         return "Medium"
#     else:
#         return "High"


import pandas as pd
import numpy as np
from datetime import datetime

def prepare_features(data, feature_list):
    """
    Prepare input features exactly as model expects
    """

    dt = datetime.fromisoformat(data["date_time"])

    hour = dt.hour
    day_of_week = dt.weekday()
    month = dt.month
    is_weekend = 1 if day_of_week >= 5 else 0
    is_rush_hour = 1 if (7 <= hour <= 9 or 16 <= hour <= 19) else 0

    # Cyclical encoding
    hour_sin = np.sin(2 * np.pi * hour / 24)
    hour_cos = np.cos(2 * np.pi * hour / 24)
    day_sin = np.sin(2 * np.pi * day_of_week / 7)
    day_cos = np.cos(2 * np.pi * day_of_week / 7)
    month_sin = np.sin(2 * np.pi * month / 12)
    month_cos = np.cos(2 * np.pi * month / 12)

    temp_celsius = float(data["temp"])
    clouds_all = int(data["clouds_all"])
    bad_weather = 0 if data.get("weather", "").lower() in ["clear sky"] else 1

    row = {
        "hour": hour,
        "day_of_week": day_of_week,
        "month": month,
        "is_weekend": is_weekend,
        "is_rush_hour": is_rush_hour,
        "hour_sin": hour_sin,
        "hour_cos": hour_cos,
        "day_sin": day_sin,
        "day_cos": day_cos,
        "month_sin": month_sin,
        "month_cos": month_cos,
        "temp_celsius": temp_celsius,
        "clouds_all": clouds_all,
        "bad_weather": bad_weather
    }

    df = pd.DataFrame([[row[f] for f in feature_list]], columns=feature_list)
    return df


def get_congestion_level(traffic):
    traffic = max(0, int(traffic))

    if traffic < 1500:
        return "Low"
    elif traffic < 3500:
        return "Medium"
    else:
        return "High"
