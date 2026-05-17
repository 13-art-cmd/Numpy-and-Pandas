import numpy as np 

a = np.linspace(1,10,9,dtype ='int64').reshape(3,3)
print(a)

b = np.linalg.inv(a)
print(b)
print('\n')

c = np.dot(a,b)
print(c)

#To find the inverse of a matrix, you must first ensure that the matrix is square (i.e., has the same number of rows and columns) and that it is non-singular (i.e., its determinant is not zero). If these conditions are met, you can use the formula for the inverse of a 2x2 matrix or apply more complex methods for larger matrices, such as Gaussian elimination or LU decomposition. In Python, you can use the NumPy library to compute the inverse of a matrix using the `numpy.linalg.inv()` function.
#Actual Mathemetical Formula :
#first calculate the determinant of a matrix A,denoted as det(A).
#secondly calculate the adjoint of the matrix A, denoted as adj(A).
#Finally, the inverse of the matrix A can be calculated using the formula:
#A^-1 = (1/det(A)) * adj(A)
#To find adjoint of a matrix A , you must first calculate the cofactor of A and then take its transpose.

d = np.array([[1,2],[3,4]])
print(d)

e = np.linalg.inv(d)
print(e)

f = d @ e
print(f)
