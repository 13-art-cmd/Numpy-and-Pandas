import numpy as np 

a = np.linspace(5,90,16,dtype ='int64').reshape(2,8)
b  = np.linspace(10,80,20,dtype = 'int64').reshape(5,4)

c = np.transpose(b)
print(b)
print('\n')
print(c)
print(b.shape == c.shape)

d = a.T
print(a)
print('\n')
print(d)
print(a.shape == d.shape)
