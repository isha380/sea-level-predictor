
    # Read data from file

    #df=pd.read_csv('epa-sea-level.csv') 
    # print (df.head())
    # print (df.info())
    # print ("shape of the data frame is ")
    # print (df.shape[0])
    # print ("Number of missing values in each column:")
    # print (df.isna().sum())
    # print ("Number of null values in each column:")
    # print (df.isnull().sum())
    # print (df.describe())
    # print (df.columns)
    # print (df.size)
    


import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats


def draw_plot():

    # -------------------------------
    # 1. Read data from file
    # -------------------------------
    df = pd.read_csv('epa-sea-level.csv')

    # -------------------------------
    # 2. Create scatter plot
    # -------------------------------
    df_copy = df.copy()
    x = df_copy['Year']
    y = df_copy['CSIRO Adjusted Sea Level']

    plt.figure(figsize=(15, 8))
    plt.scatter(x, y)  # Scatter plot of actual data

    # -------------------------------
    # 3. Create first line of best fit (using ALL data)
    # -------------------------------
    result = stats.linregress(x, y)
    slope=result.slope
    intercept=result.intercept

    def myfunc(x):
        return slope * x + intercept

    # Extend years till 2050
    years = list(range(1880, 2051))
    new_predictions = [myfunc(i) for i in years]

    # Plot first regression line
    plt.plot(years, new_predictions)

    # -------------------------------
    # 4. Create second line of best fit (Year >= 2000)
    # -------------------------------
    filtered_df = df_copy[df_copy['Year'] >= 2000]

    x2 = filtered_df['Year']
    y2 = filtered_df['CSIRO Adjusted Sea Level']

    result2 = stats.linregress(x2, y2)
    new_slope=result2.slope
    new_intercept=result2.intercept
    def myfunc2(x):
        return new_slope * x + new_intercept

    # Extend years from 2000 to 2050
    years2 = list(range(2000, 2051))
    new_predictions2 = [myfunc2(i) for i in years2]

    # Plot second regression line
    plt.plot(years2, new_predictions2)

    # -------------------------------
    # 5. Add labels and title
    # -------------------------------
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')

    # -------------------------------
    # 6. Save plot and return (DO NOT MODIFY)
    # -------------------------------
    plt.savefig('sea_level_plot.png')
    return plt.gca()