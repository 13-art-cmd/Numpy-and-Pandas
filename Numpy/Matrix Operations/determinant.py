import numpy as np 

a = np.linspace(1,10,9,dtype = 'int64').reshape(3,3)

b = np.linalg.det(a)
print(a)
print('\n')
print(b)
#To calculate the determinant of a matrix using the formula |A| = a(ei − fh) − b(di − fg) + c(dh − eg)

c = np.arange(10,100,10).reshape(3,3)
print(c)

d = np.linalg.det(c)
print(d)

e = np.full((3,3),10,dtype = 'int64')
print(e)
f = np.linalg.det(e).astype('int64')
print(f)