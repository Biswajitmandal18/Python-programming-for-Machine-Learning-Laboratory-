import pandas as pd 
df=pd.read_csv('sample.csv') 
print("dataframe from csv") 
print(df) 

df_json=pd.read_json("sample.json")
print(df_json)  

