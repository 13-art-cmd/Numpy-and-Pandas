import numpy as np

a = np.ones((4,2),dtype = 'int64')
b = np.zeros((5,2),dtype =  'int64')
e = np.arange(10,165,10,dtype ='int64').reshape(4,4)
h = np.linspace(10,100,12,endpoint = True,dtype = 'int64').reshape(4,3)



print(a)
print('\n')
print(b)
print('\n')
print(e)
print('\n')
print(h)
print('\n')

c = a.reshape(2,4)
d = b.reshape(2,5)

#Multiple shapes of an particular array is possible using reshape function.
f = e.reshape(8,2)
g = e.reshape(2,8)
i = h.reshape(2,6)

#Numpy can also calculate the shape of the array automatically by using -1 as one of the dimensions in reshape functions.
j = i.reshape(12,-1)

print(f);print('\n');print(g)
print('\n')
print(c)
print('\n')
print(d)
print('\n')
print(i)
print('\n')
print(j)


