import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson"
response = requests.get(url).json()
features = response['features']
df = pd.DataFrame([
    {
        "Place": f["properties"]["place"],
        "Magnitude": f["properties"]["mag"],
        "Time": pd.to_datetime(f["properties"]["time"], unit='ms'),
        "Depth": f["geometry"]["coordinates"][2],
    }
    for f in features
])

df = df[df['Magnitude'] > 3.0]
df = df.dropna()
mean_mag = df_filtered['Magnitude'].mean()
median_mag = df_filtered['Magnitude'].median()
max_mag = df_filtered['Magnitude'].max()
print(f"Середня магнітуда: {mean_mag:.2f}")
print(f"Медіанна магнітуда: {median_mag:.2f}")
print(f"Максимальна магнітуда: {max_mag:.2f}")
top5 = df.nlargest(5, 'Magnitude')[['Place', 'Time', 'Magnitude']]
print("Топ-5 найсильніших землетрусів:")
print(top5)
cor = df_filtered['Magnitude'].corr(df_filtered['Depth'])
print(f"Коефіцієнт кореляції: {cor:.4f}")
df_filtered['Region'] = df_filtered['Place'].str.split(',').str[-1].str.strip()
region_counts = df_filtered['Region'].value_counts()
top_region = region_counts.idxmax()
max_count = region_counts.max()
print(f"Регіон з найбільшою кількістю землетрусів: {top_region} ({max_count} подій)")
print("\nТоп-5 найактивніших регіонів:")
print(region_counts.head(5))
plt.figure(figsize=(10, 6))
plt.scatter(df_filtered['Depth'], df_filtered['Magnitude'], alpha=0.5, color='teal')
plt.title('Зв’язок між Глибиною та Магнітудою землетрусів')
plt.xlabel('Глибина (км)')
plt.ylabel('Магнітуда')
plt.show()