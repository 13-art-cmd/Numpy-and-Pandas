import numpy as np

a = np.linspace(10,100,12,endpoint = False,dtype = 'int64').reshape(3,4)
d = np.linspace(100,1000,10,endpoint = True,dtype = 'int64').reshape(2,5)

print(a.itemsize)
print(a.nbytes)   #8 x 12 = 96.
print(a)

b = np.transpose(a)
c = d.T
print(b)
print(c)
print(a.shape)
print("You can notice the change in shape of the array.")
print(b.shape)
print(c.shape)

