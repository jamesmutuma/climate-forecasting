# import libraries
import pandas as pd
import matplotlib.pyplot as plt
#import climate_data from climate.py
from climate import climate_data
# Convert the 'date' column from string format to proper datetime format
climate_data['date'] = pd.to_datetime(climate_data['date'])

# Set 'date' as the index and resample the data into daily averages
# 'D' means daily frequency, and mean() calculates average values per day
daily_data = climate_data.set_index('date').resample('D').mean()

# Create a figure with a specific size (width=12, height=6)
plt.figure(figsize=(12,6))

# Plot the daily average temperature ('T' column) against time (date index)
plt.plot(daily_data.index, daily_data['T'], color='b')

# Add a title to the graph
plt.title('Daily Average Temperature Trend (Kiambu)')

# Label the x-axis (time)
plt.xlabel('Date')

# Label the y-axis (temperature values)
plt.ylabel('Temperature (°C)')

# Add grid lines to make reading values easier
plt.grid(True)

# Display the plot
plt.show()
