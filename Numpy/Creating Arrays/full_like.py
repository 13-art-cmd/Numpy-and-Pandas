import numpy as np 

a = np.zeros(shape = (3,3),dtype ='int64')
b = np.ones(shape = (2,2),dtype = 'int64')

#In this section we will study full_like in details.
#full_like syntax = np.full_like(a,fill_value,dtype) as beginner we will only use upto dtype.

c = np.full_like(a,fill_value = 7,dtype='int64')
d = np.full_like(a.shape,fill_value = 10,dtype = 'int32')
e = np.full_like(b,fill_value = "Raj",dtype = 'U12')

print(e)
print(c)
print(d)

