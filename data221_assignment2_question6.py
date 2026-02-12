import pandas as pd
crime_dataframe = pd.read_csv('crime.csv')
crime_dataframe['risk'] = crime_dataframe['ViolentCrimesPerPop'].apply(
    lambda x: "high crime rate" if x >=0.5 else "low crime rate")

unemployed_crime_risk = crime_dataframe.groupby('risk')['PctUnemployed'].mean()

print(crime_dataframe['risk'])
print("high crime rate percent: ",unemployed_crime_risk["high crime rate"]*100 , "%")
print("low crime rate percent: ",unemployed_crime_risk['low crime rate']*100 , "%")