#threee steps for unknown parts of data set:
#1. unkonwn columns, rows
#2. What type of data
#3. Missing data

# info()
# methods

# What we know by  the info method:
# 1. number of rows and columns 
# 2. columns NameError
# 3. int64, float64, object
# 4. non null columns
# 5. memory use of data frame
import pandas as pd

df=pd.read_csv("C:\\Users\msi-pc\Downloads\Sales_data.csv")
print(df)

print(df.info())