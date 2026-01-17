import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statistics as stats

data = pd.read_csv('Titanic Dataset.csv')
print(data.head())
print(data.dtypes)
print(data.isnull().sum())
Average_Age = np.mean(data['Age'])
print('The calculated average age of the passengers on the ship is', Average_Age)
Average_Fare = np.mean(data['Fare'])
print('The calculated average fare price for the passengers on the ship is', Average_Fare)

Median_Age = np.median(data['Age'])
print('The passengers onboard were either younger or older than', Median_Age)
Median_Fare = np.median(data['Fare'])
print('The passengers onboard paid more or less than', Median_Fare, 'for their fare.')
mode_age = stats.mode(data['Age'])
print('The true average age of the passengers on the ship is', mode_age)

def numberclass(x):
    if x == (1):
        x= 'first'
        return x
    elif x == (2):
        x = 'second'
        return x
    elif x == (3):
        x = 'third'
        return x
    else:
        x = 'staff'
        return x

mode_class = numberclass(stats.mode(data['Pclass']))

print('The average passenger was in', mode_class, 'class')

mode_gender = data['Gender'].value_counts().index[0]
print("Average passenger was ", mode_gender)

