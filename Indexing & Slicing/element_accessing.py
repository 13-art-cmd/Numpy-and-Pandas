import numpy as np 

m1 = np.array([1,2,3])
m2 = np.array([[1,2,3],[4,5,6]])
m3 = np.array([[[1,2,3],[4,5,6],[7,8,9]]])

print(m1.shape,m2.shape,m3.shape)

#To get a specific element in the matrix(Depends on the dimensional of the array) - Syntax = m[r,c]
print(m1[1])
print(m2[1,1])
print(m3[0,1,1])

#to print a specific row 
print(m1[:])
print(m2[0,:])
print(m3[0,1,:])

#to print a specific column 
print(m1[2])
print(m2[:,0])
print(m3[0,:,2])

#To change a particular element in the matrix
m1[0] = 10
m1[1] = 20
m1[2] = 30
print(m1)

m2[0][2] = 90
print(m2)

m3[0][2][2] = 10000
print(m3)

