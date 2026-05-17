import numpy as np 

a = np.arange(1,10,1).reshape(3,-1)
b = np.full_like(a,7,dtype = 'int64') ;

c = np.multiply(a,2)
d = np.add(a,b)
e = np.divide(b,7).astype('int64')
f = np.subtract(a,1)
g = np.power(b,2)
h = np.remainder(b,2)

print(a)
print('\n')
print(b)
print('\n')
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
