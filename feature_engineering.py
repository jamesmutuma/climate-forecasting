# DATA ENGINEERING PIPELINE
# import libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
# import climate_data from climate.py
from climate import climate_data
# data loading and cleaning
# convert data column to datetime formart
climate_data['date'] = pd.to_datetime(climate_data['date'])
#sort data by time (very important for time series data)
climate_data =climate_data.sort_values('date')
# remove duplicate rows if any
climate_data = climate_data.drop_duplicates()
# remove missing values
climate_data =climate_data.dropna()

# feature engineering
# extract time-based features from the data column
climate_data['year'] =climate_data['date'].dt.year
climate_data['month'] =climate_data['date'].dt.month
climate_data['day'] =climate_data['date'].dt.day
climate_data['hour'] =climate_data['date'].dt.hour
climate_data['dayofweek'] =climate_data['date'].dt.dayofweek

# select model features and target variable
model_data = climate_data[[
    'p',
    'T',
    'Tpot',
    'Tdew',
    'rh',
    'VPmax',
    'VPact',
    'VPdef',
    'sh',
    'H2OC',
    'rho',
    'wv',
    'max. wv',
    'wd',
    'rain',
    'raining',
    'SWDR',
    'PAR',
    'max. PAR',
    'Tlog',
    'month',
    'day',
    'hour'
]]
# handle outliesrs/bad values
#replace unrealistic values 
model_data = model_data.replace(-9999, np.nan)
#remove rows with missing values after replacement
model_data =model_data.dropna()
# scaling(important for ML models)
# initialize the scaler
scaler = MinMaxScaler()
# fit and transform the data
scaled_array = scaler.fit_transform(model_data)
# convert the scaled array back to a DataFrame
scaled_data = pd.DataFrame(scaled_array, columns=model_data.columns)
# output checks
print("Original dataset shape:", climate_data.shape)
print("Model dataset shape:", model_data.shape)
print("Scaled dataset shape:", scaled_data.shape)

print("\nData engineering completed successfully!")

#show preview
print(scaled_data.head())