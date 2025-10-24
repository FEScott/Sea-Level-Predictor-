import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    m1, c1, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred1 = np.arange(df['Year'].min(), 2051)
    plt.plot(x_pred1, m1*x_pred1 + c1, label='Best fit: all data')

    # Create second line of best fit
    # isolate data after year 2000
    df_2000 = df[
        (df['Year'] >= 2000)
    ]
    m2, c2, _, _, _ = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_pred2 = np.arange(2000, 2051)
    plt.plot(x_pred2, m2*x_pred2 + c2, label='Best fit: post 2000')    

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()