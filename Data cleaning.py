import pandas as pd
import numpy as np

data ={ 'Transaction ID':[101,102,103,104,105,106,107,108],
'User ID':['0001','0002','0004','0005','0006','0007','0001','0005'],
'product Name':['Laptop','Mouse','Keyboard','Laptop','laptop','laptop','monitor','Tablet'],
'price%':['1200','25.90','80','1200','1200','1200','350','450'],
'quantity':[1,2,1,np.nan,1,1,1,1],
'status':['ok','ok','N/A','ok','ok','N/A','OK','ok'],
'discount':[0.1,0,0.1,0.1,0,0,0,0]
}

df=pd.DataFrame(data)
print(df)
df.loc[5, 'product Name'] = np.nan
df.loc[7] = ['109', '0006', 'monitor', '350', 1, 'N/A', 0]
print(df)
print(df.dtypes)

df.rename(columns={'Transaction ID':'Transaction ID'}, inplace=True)
print(df)   

df['status'].replace('N/A',np.nan,inplace=True)
print(df['status'].value_counts(dropna=False))

df['price%'] = df['price%'].astype('float')
print(df.dtypes)
df['total Price'] = df['price%'] 
df['quantity'] (1 - df['discount'])
print(df)

df.dropna(subset=['product Name'], inplace=True)
median_quantity = df['quantity'].median()
df['quantity'].fillna(median_quantity, inplace=True)
print(df)

df.drop_duplicates(subject=['Transaction ID'], keep='first', inplace=True)
print(df.shape)
df.filter=df[df(['discount_price'])>100(df['status']=='ok')]
print(df.filter)[['Transaction ID', 'User ID', 'product Name', 'total Price' ]]