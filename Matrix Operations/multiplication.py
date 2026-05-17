import numpy as np 

a = np.full(shape = (3,3),fill_value = 9,dtype = 'int64')
b = np.linspace(10,90,9,endpoint = True,dtype = 'int64').reshape(3,3)

#To perform matrix multiplication we can use the dot function or the @ operator.

#Important Rule for Matrix multiplication : The columns of first matrix = rows of the second matrix.
#Method1
c = np.dot(a,b)
print(c)
print('\n')
print(a)
print('\n')
print(b)

d = np.full((2,3),5,dtype ='int64')
e = np.full_like(a,5,dtype = 'int64')
#Method2
f = d @ e

print(d)
print('\n')
print(e)
print('\n')
print(f)
print('\n')

#Method3 
g = np.matmul(e,b)
print(e)
print(b)
print(g)

#dot product works for vectors as well as matrices, while matmul is specifically designed fro matrix multiplication and doesn't support the vector dot product.