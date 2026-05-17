import numpy as np
import pandas as pd

read1 = pd.read_csv("Dataset1.csv")
print(read1)

#print(read1.describe())    #Describes all parameters like mean,std,var,25%,75%,505,max,min,count
#print(read1.info())        #SHows info of columns descriptions and their data types
#Series  =  1D -> pd.Series(data,index = index)

read2 = pd.Series(["hello","roll","no",23],index = [1,2,3,4])
print(read2)

read3 = { "Name":["Raj","Maninder","sukhi"],
        "Age":[20,20,21],
        "index" : [1,2,3]}
print(pd.DataFrame(read3))

read4 = pd.Series(np.linspace(10,20,4,dtype = 'int64'),index = [1,2,3,4])
print(read4)

#To get information about index values
print(read4.index)

#Series
#Series can also be declared using dict values
d1 = {"a":1,"b":2,"c":3}
print(pd.Series(d1))

read5 = pd.Series(d1,index = ["a","b","c","d","e"])   # For d and e it will o]print NaN
print(read5)

#Constant Number
read6 = pd.Series(5,index = [1,2,3,4,5])
print(read6)
#Series has a single datatype
print(read6.dtype)
# If you want element in array wise 
print(read6.array)   #Always be an extension array
print(read4.array)

print(read5["b"].astype('int64'))
print(read5["d"])

print("d" in read5)

#We can access a particular index value in Series using get
print(read5.get("c"))

#Series can also be passed in numpy arithmetic operations
a = read5 + 2
print(a)


#Name attribute
read7 = pd.Series([4,8,12,16,30],name = "Pandas")
print(read7)

#To rename it use rename keyword
read7.rename("Good")
print(read7)

print("Pandas")