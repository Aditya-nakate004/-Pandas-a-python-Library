"""
1. how big is your dataset
2. What are name of colume

shape and column
shpe ......shows the size of datasrt
colume.......show the name of colume
"""

import pandas as pd
data={
    "e_id":[1,2,3,4,5,6,7,8],
    "e_name":['Adi','Ram','Sham','Gita','RAj','Mahesh','Sbita','Shita'],
    "e_sallary":[2000,300000,40000,300000,20000,200000,30000,400000],
    "purformance_score":[100,89,98,78,78,90,67,89]
}

df=pd.DataFrame(data)
print("Sample DataFrame")
print(df)
print(f'shape:{df.shape}')
print(f'colume:{df.columns}')
