import numpy as np 
import pandas as pd 

df = pd.read_csv("Dataset1.csv")
#print(df)   To print the whole csv 
# pandas works mainly with Series(1D data) and DataFrame(2D table)
print(df.head())   #Prints first five rows of data
print(df.tail())   #Prints last five rows of data


s = pd.Series([10,20,30,40,50],index = ["Hello","I","am","here","learner"])  #Providing the same number of index values as data is given 
print(s)

s = pd.Series([10,20,30],index = ['a','b','c'])    #Both s are different.
print(s)

#DataFrame(2D)
data = { "Name":["a","b","c"],
        "age":["19","20","21"]}
df1 = pd.DataFrame(data)

print(df1.columns)
#Understanding your data
print(df.shape)
print(df.columns)
print(df.dtypes)

print(df.ndim)
print("\n")

print(df.describe())
print("\n")
#print(df.info())

#print(df[["Enrollment_number","First_name"]])

