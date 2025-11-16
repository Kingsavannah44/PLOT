import pandas as pd
import csv as csv

data = {
    'Name': ['Johnte', 'Bob', 'Charlie','King', 'Shirleen'],
    'Age': [24, 27, 22, 32, 29],
    'height': [5.5, 6.0, 5.8, 5.9, 5.7],
    'weight': [130, 180, 150, 160, 140],
}

Students = pd.read_csv('Students.csv')
print(Students)




