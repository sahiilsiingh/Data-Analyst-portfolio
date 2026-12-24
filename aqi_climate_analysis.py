import pandas as pd

import matplotlib.pyplot as plt


df = pd.read_csv("global_cities_aqi_climate_2022_2026.csv")
print(df.head())

print("Shape:", df.shape)
print("Duplicates:", df.duplicated().sum())
print("Total Nulls:", df.isnull().sum().sum())


df['date'] = pd.to_datetime(df['date'])

city_counts = df['city'].value_counts()
print("\nSabse kam data wali cities:")
print(city_counts.tail(10))


outliers = df[df['us_aqi_mean'] > 500]
print(f"\nUS AQI Mean > 500 rows: {len(outliers)}")
print(outliers[['city', 'date', 'us_aqi_mean', 'us_aqi_max', 'pm10_max']].head(10))


top_polluted = df.groupby('city')['us_aqi_mean'].mean().sort_values(ascending=False).head(10)
print("\nTop 10 Polluted Cities (Avg US AQI):")
print(top_polluted.round(2))

cleanest = df.groupby('city')['us_aqi_mean'].mean().sort_values(ascending=True).head(10)
print("\nTop 10 Cleanest Cities (Avg US AQI):")
print(cleanest.round(2))

region_summary = df.groupby('region')[['us_aqi_mean', 'pm2_5_mean', 'pm10_mean']].mean().sort_values('us_aqi_mean', ascending=False)
print("\nRegion Summary:")
print(region_summary.round(2))

yearly_trend = df.groupby('year')[['us_aqi_mean', 'pm2_5_mean', 'temperature_2m_mean']].mean()
print("\nYearly Trend:")
print(yearly_trend.round(2))

hazardous_days = df[df['aqi_category'] == 'Hazardous']['city'].value_counts()
print("\nHazardous Days by City:")
print(hazardous_days.head(10))

cols = [
    'temperature_2m_mean', 'precipitation_sum', 'wind_speed_10m_max',
    'relative_humidity_2m_mean', 'pm2_5_mean', 'pm10_mean',
    'nitrogen_dioxide_mean', 'ozone_mean', 'carbon_monoxide_mean',
    'sulphur_dioxide_mean', 'us_aqi_mean'
]

corr_matrix = df[cols].corr()
print("\nUS AQI ke sath sabse strong correlation:")
print(corr_matrix['us_aqi_mean'].sort_values())

df['is_weekend'] = df['day_of_week'].isin(['Saturday', 'Sunday'])
df['temp_range'] = df['temperature_2m_max'] - df['temperature_2m_min']
df['pm2_5_to_pm10_ratio'] = df['pm2_5_mean'] / df['pm10_mean']
df['is_hazardous'] = df['aqi_category'] == 'Hazardous'

print("\nWeekend vs Weekday Avg US AQI:")
print(df.groupby('is_weekend')['us_aqi_mean'].mean().round(2))

plt.figure(figsize=(10, 5))
top_polluted.plot(kind='bar', color='tomato')
plt.title('Top 10 Most Polluted Cities (Avg US AQI, 2022-2026)')
plt.ylabel('Average US AQI')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_10_polluted_cities.png", dpi=300, bbox_inches='tight')
plt.show()

monthly_avg = df.groupby('month')['us_aqi_mean'].mean()
plt.figure(figsize=(8, 4))
monthly_avg.plot(kind='line', marker='o', color='navy')
plt.title('Average Monthly US AQI Trend (Global)')
plt.xlabel('Month (1=Jan, 12=Dec)')
plt.ylabel('Avg US AQI')
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_aqi_trend.png", dpi=300, bbox_inches='tight')
plt.show()