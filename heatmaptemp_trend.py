# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import climate_data from climate.py
from climate import climate_data

# Convert date column to datetime format
climate_data['date'] = pd.to_datetime(climate_data['date'])

# Extract useful time features
climate_data['month'] = climate_data['date'].dt.month
climate_data['day'] = climate_data['date'].dt.day

# Create pivot table (Month vs Day vs Temperature)
heatmap_data = climate_data.pivot_table(
    values='T',
    index='month',
    columns='day',
    aggfunc='mean'
)

# Set figure size
plt.figure(figsize=(14, 6))

# Draw heatmap AND store it in a variable (IMPORTANT FIX)
ax = sns.heatmap(
    heatmap_data,
    cmap='coolwarm',
    cbar=True,
    linewidths=0.3
)

# Add label to color bar (your KEY)
cbar = ax.collections[0].colorbar
cbar.set_label('Temperature (°C)', rotation=90)

# Add title and labels
plt.title('Temperature Heatmap (Kiambu - Month vs Day)')
plt.xlabel('Day of Month')
plt.ylabel('Month')

# Show plot
plt.show()