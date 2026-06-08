# import libraries
import pandas as pd
import matplotlib.pyplot as plt
#import climate_data from climate.py
from climate import climate_data

# Convert the 'date' column to datetime format
climate_data['date'] = pd.to_datetime(climate_data['date'])

# Set date as index and calculate total rainfall per day
daily_rainfall = climate_data.set_index('date').resample('D')['rain'].sum()

# Create the plot
plt.figure(figsize=(12,6))

# Plot daily total rainfall
plt.plot(daily_rainfall.index, daily_rainfall, color='green')

# Add title and labels
plt.title('Daily Total Rainfall Trend (Kiambu)')
plt.xlabel('Date')
plt.ylabel('Total Rainfall (mm)')

# Add grid
plt.grid(True)

# Display the graph
plt.show()