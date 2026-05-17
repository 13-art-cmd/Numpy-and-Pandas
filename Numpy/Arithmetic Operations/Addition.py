import numpy as np

a = np.ones(shape = (3,3),dtype ='int64');
b = np.full_like(a,5);

c = a + b

print(c)