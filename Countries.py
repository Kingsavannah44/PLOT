import pandas as pd

data = {
    'name':[ 'kenya','S.africa', 'Ghana','Irac','Uganda','Tanzania','S.Korea','Chad','Madacascar','Mozambique'],
    'cities':['Nairobi','Capetown','Accra','Ismabad','Kampala','Dodoma','Soul','eijing','Layan','Labat'],
    'population':[100000000,20002000,30000000,400000000,545000000,3000000000,30000000,900000000,33000000,400000000]
 }

df = pd.DataFrame(data)
print(df)