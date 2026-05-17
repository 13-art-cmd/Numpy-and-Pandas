import numpy as np

a = np.full((3,3),7,dtype  = 'int64')
b = np.full_like(a,3,dtype = 'int64')

#Besides operators numpy also provides function to perform arithmetic operations.
c = np.add(a,b)
d = np.subtract(a,2)
e = np.multiply(a,b)
f = np.divide(a,b).astype('int64')
g = np.power(a,3)  #This will calculate the power of each element in the matrix a to 3.
h = np.remainder(a,b) #this will divide the matrix a by b and return the remainder of each element in the resulting matrix.

print(c)
print('\n')
print(d)
print('\n')
print(e)
print('\n')
print(f)
print('\n')
print(g)
print('\n')
print(h)

