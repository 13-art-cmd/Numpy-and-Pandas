import numpy as np

a = np.zeros((5,5),dtype = 'int64')
b = np.ones((4,4,4),dtype = 'int64')

#Let's study full in details
#Syntax = np.full(shape,fill_value,dtype) as beginner we will onlu use shape and fill_value,dtype.

c = np.full(shape = (3,3),fill_value = 7,dtype = 'int64')
d = np.full((4,4),9.4,dtype='float32') #you can directly give the variable without mentioning the parameter name but for better understanding in beginning make sure to use it more.
e = np.full(shape = (3,3),fill_value = "Raj",dtype ='U4') #U2 means unicode string of length 2 ,if we are given a larger string you can increase the unicode number like U4,U7.

print(c)
print(d)
print(e)