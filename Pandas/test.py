import numpy as np 
import pandas as pd

a = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
print(a)

df1 = pd.DataFrame(a,columns = ["Maths","English","Science"])
print(df1)

b = df1.mean(axis = 0)
print(b)

c = df1.mean(axis = 1)
print(c)

df = pd.read_csv("Dataset1.csv")
print(df.ndim)
print(df.shape)
#print(df[:3])
print(df[:])

#df.head()
#df.info()
print(df["CGPA"])

print(df.loc[4,"First_name"])
print(df.iloc[5,:])
print(df.iloc[0,:])
print(df.dtypes)
print(df.iloc[2,3])