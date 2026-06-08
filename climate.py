import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import numpy as np
import seaborn as sns
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM
from sklearn.model_selection import train_test_split
import geopandas as gpd
from sklearn.cluster import KMeans
import plotly.express as px
import folium

import os
os.environ["OMP_NUM_THREADS"] = "1"
#load the dataset
climate_data = pd.read_csv("F:\\SCHOOL WORK\\class notes\\finan project\\weather dataset\\cleaned_weather.csv")
#display the first few rows of the dataset
print(climate_data.head(5))
# Display the last few rows of the dataset to understand its structure
print(climate_data.tail(5))
# Generate descriptive statistics for the climate_data DataFrame
print(climate_data.describe())
#cleaning the data which is already clean so our focus will be on filling up null values
print(climate_data.info())
# check for missing values in the dataset
missing_values = climate_data.isnull().sum()
# check for duplicates in the dataset
duplicate_rows = climate_data.duplicated().sum()
# display the results
print("Missing Values: ", missing_values, "\nDuplicate Rows: ", duplicate_rows)
# show duplicates since there are some
duplicates = climate_data[climate_data.duplicated()]
print(duplicates)
# drop duplicates
climate_data = climate_data.drop_duplicates()
# confirm that duplicates have been removed
print(climate_data.duplicated().sum())



