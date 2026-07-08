import pandas as pd
import numpy as np
from datetime import datetime
import random

np.random.seed(42)
random.seed(42)

start_date = datetime(2022, 1, 1, 0, 0, 0)
end_date = datetime(2023, 12, 31, 23, 0, 0)
date_range = pd.date_range(start=start_date, end=end_date, freq='H')

holidays = ['2022-01-01', '2022-07-04', '2022-11-24', '2022-12-25',
            '2023-01-01', '2023-07-04', '2023-11-23', '2023-12-25']
holiday_dates = pd.to_datetime(holidays).date

weather_conditions = [
    ('Clear', 'clear sky', 0.4),
    ('Clouds', 'scattered clouds', 0.3),
    ('Clouds', 'overcast clouds', 0.15),
    ('Rain', 'light rain', 0.1),
    ('Rain', 'moderate rain', 0.03),
    ('Snow', 'light snow', 0.02)
]

data = {'date_time': date_range, 'holiday': [], 'temp': [], 'rain_1h': [], 
        'snow_1h': [], 'clouds_all': [], 'weather_main': [], 
        'weather_description': [], 'traffic_volume': []}

print(f"Generating {len(date_range):,} records...")

for idx, dt in enumerate(date_range):
    if (idx + 1) % 2000 == 0:
        print(f"Progress: {idx+1:,}/{len(date_range):,}")
    
    is_holiday = 1 if dt.date() in holiday_dates else 0
    data['holiday'].append('Yes' if is_holiday else 'None')
    
    base_temp = 283
    seasonal = 15 * np.sin(2 * np.pi * (dt.month - 1) / 12)
    daily = 5 * np.sin(2 * np.pi * dt.hour / 24)
    temp = base_temp + seasonal + daily + np.random.normal(0, 3)
    data['temp'].append(round(temp, 2))
    
    weather = random.choices(weather_conditions, weights=[w[2] for w in weather_conditions])[0]
    data['weather_main'].append(weather[0])
    data['weather_description'].append(weather[1])
    
    rain = np.random.exponential(2) if weather[0] == 'Rain' else 0
    data['rain_1h'].append(round(rain, 2))
    
    snow = np.random.exponential(1.5) if weather[0] == 'Snow' and dt.month in [12, 1, 2] else 0
    data['snow_1h'].append(round(snow, 2))
    
    clouds = np.random.randint(0, 20) if weather[0] == 'Clear' else np.random.randint(70, 100)
    data['clouds_all'].append(clouds)
    
    hour, day_of_week = dt.hour, dt.weekday()
    
    if 7 <= hour <= 9:
        base_traffic = 4500
    elif 16 <= hour <= 19:
        base_traffic = 5000
    elif 0 <= hour <= 5:
        base_traffic = 800
    else:
        base_traffic = 3000
    
    if day_of_week >= 5:
        base_traffic *= 0.6
    if is_holiday:
        base_traffic *= 0.4
    if weather[0] == 'Rain':
        base_traffic *= 0.85
    elif weather[0] == 'Snow':
        base_traffic *= 0.7
    
    traffic = base_traffic + np.random.normal(0, base_traffic * 0.15)
    data['traffic_volume'].append(max(0, int(traffic)))

df = pd.DataFrame(data)
df.to_csv('raw/traffic_data.csv', index=False)
print(f"\nGenerated {len(df):,} records")
print(f"Saved to: raw/traffic_data.csv")
print("\nFirst 5 rows:")
print(df.head())