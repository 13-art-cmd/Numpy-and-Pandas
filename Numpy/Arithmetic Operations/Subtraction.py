import numpy as np 

a = np.linspace(5,10,9,endpoint = True,dtype ='int64').reshape(3,3);
b = np.arange(10,100,10,dtype = 'int64').reshape(3,3);

print(a)
print('\n')
print(b)
print('\n')

c = a-b
print(c)