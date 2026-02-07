import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')
print(data.head(5))
print(data.dtypes)
sns.set_style('whitegrid')
sns.countplot(x='Survived', data=data)
plt.show()
sns.countplot(x='Gender', hue='Survived', data=data)
plt.show()

sns.countplot(x='Survived', data=data, palette='winter')
plt.show()
sns.countplot(x='Gender', hue='Survived', data=data, palette='winter')
plt.show()

sns.countplot(x='Embarked', data=data)
plt.show()
sns.countplot(x='Embarked', data=data)
plt.xticks(rotation=30, fontsize=20)
plt.show()

num_data=data.drop(['Name', 'Ticket', 'Cabin', 'Embarked', 'Gender'], axis=1)

labels = ['PassengerId', 'Survived', 'Pclass', 'Age', 'SibSp', 'Fare']

for label in labels:
    plt.boxplot(num_data[label])
    print('Distribution of', label)
    plt.show()

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
num_data = scaler.fit_transform(num_data)
