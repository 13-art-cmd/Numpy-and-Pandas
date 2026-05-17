import numpy as np

a = np.full((3,3),8,dtype = 'int64')
b = np.full_like(a,4,dtype ='int64')

c = a/b ;  #This will print the matrix value in float as the division of two integers will result in a float value.
d = (a/b).astype('int64') #This will print the matrix value in integer as  we are converting the float value to integer using astype() method.
print(c)
print('\n')
print(d)