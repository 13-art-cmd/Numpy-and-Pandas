import numpy as np 

a = np.full((3,3),7,dtype = 'int64')
b = np.full((3,3),9,dtype = 'int64')

c = a*b;
print(c)

print('\n')

d = 7*a
print(d)
