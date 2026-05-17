import numpy as np

a = np.empty(shape =(3,3),dtype = 'int64')
print("Before Assigning:")
print(a)

a[0][0] = 1
a[0,1] = 2
a[0,2] = 3
print("After Asssigning:")
print(a)
