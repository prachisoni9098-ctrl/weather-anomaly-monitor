import pandas as pd
import numpy as np

print("==================================================")
print("☀️ DATA SCIENCE PROJECT 2: WEATHER MONITOR")
print("==================================================\n")

# 1. STORAGE MATRIX: storing raw weekly temprature and rain stats in a dictionary
weather_raw_data = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    'Temperature_C': [32.5, 38.0, 41.2, 43.5, 39.1, 35.4, 30.2],
    'Rainfall_mm': [0.0, 0.0, 0.0, 12.5, 4.2, 0.0, 25.1]
}

# PIPELINE SETUP: transforming raw climate dictionary into a structured dataframe
df = pd.DataFrame(weather_raw_data)

# 2. STATISTICS MODULE: automatically the average weekly temprature baseline
average_temp = df['Temperature_C'].mean()

# 3. RISK ASSESSMENT MATRIX: triggering a critical heatwave warning if temp crosses 40 degrees
df['Heat_Alert'] = np.where(df['Temperature_C'] > 40, '🚨 CRITICAL HEAT WAVE', 'Normal')

print("📊 --- WEEKLY WEATHER REPORT CARD ---")
print(df.to_string(index=False))
print("-" * 50)
print(f"🌡️ Average Weekly Temperature: {average_temp:.1f}°C")
print("==================================================")
