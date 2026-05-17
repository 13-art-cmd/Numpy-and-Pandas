import numpy as np

a = np.array([1,2,3,4,5])
b = np.array([[1,2,3],[4,5,6],[7,8,9]])
c = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)

print(a.shape)
print(b.shape)
print(c.shape)

print(a.size)
print(b.size)
print(c.size)

print(a.dtype)
print(b.dtype)
print(c.dtype)  


