import numpy as np

a = np.array([[1,2,3],[4,5,6]],dtype = 'float32')    #I can set the data type accordingly me.
b = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]],dtype ='int32')
c = np.array(["Raj","Tshring"])

#Shape of a matrix(If 1D array simply returns the number of elemeents in it.)
s1 = a.shape
s2 = b.shape
print(s1,s2)

#To calculate the dimension of an array
n1 = a.ndim
n2 = b.ndim
print(n1,n2)

#To calculate the number of elements in the matrix
size1 = a.size
size2 = b.size
print(size1,size2)

#To show the datatype of an array
dt1 = a.dtype
dt2 = b.dtype
dt3 = c.dtype
print(dt1,dt2,dt3)

