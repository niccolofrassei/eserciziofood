import pandas as pd
df = pd.read_csv('dataset/food-inspections.csv')
print(df['Facility Type'].value_counts())
