import pandas as pd 
data={
    "name":["Alice","charchile","Bob"],
    "age":[25,30,35],
    "city":['NewYork','Sanfranisco','Los Angless']
} 

df=pd.DataFrame(data) 
print(df) 
print("\Age in column") 
print(df["age"]) 
print("Row at index")
print(df.iloc[1]) 