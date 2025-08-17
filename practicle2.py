import pandas as pd

data= {
    "Name":['Ram','Sham','Ganish'],
    "Age":['23','22','32'],
    "city":['mumbai','dhile','csn']
}

df=pd.DataFrame(data)
print(df)
print(df.info())
df.to_csv("output.csv")