import numpy as np 
"""We will cover Higher Dimension BRoadcasting Later"""
a = np.linspace(10,100,9,endpoint = False,dtype = 'int64').reshape(3,3)
print(a)

#numpy offers broadcasting that perform operations on different shapes without explicitly reshaping them.
b = np.arange(10,40,10,dtype = 'int64').reshape(3)
print(b)

c = a+b    #Broadcasting that added b array in each row of a array.
print(c)


#Rules of Broadcasting:
#Compare shapes from right to left
#Two dimensions are compatible if:
#They are equal, OR
#One of them is 1

d = np.linspace(10,50,16,dtype = 'int64').reshape(16,1)
print("\n")
print(d)

e = np.linspace(40,80,16,dtype = 'int64').reshape(16)
print("\n")
print(e)

f = d + e 
print(f)

g = np.linspace(10,30,9,dtype = 'int64').reshape(3,-1)
print("\n")
print(g)

h =np.full((3,),9,dtype = 'int64')
print("\n")
print(h)

i = g+h
print("Broadcasted array:")
print(i)

j = np.array([[1],[2],[3]])
print("\n")
print(j)
"""print(j.shape)
print(j.size)
print(j.itemsize)
print(j.ndim)"""

k = np.array([[1,2,3]])
print(k)
print(k.shape)

l = j + k
print(l)            #Create duplicate idea of both array into full (3,3) and then broadcast them together.

"""Shape ALignment Rule = Always check for shape from RHS to LHS
for example = Suppose shape of arr1 = (2,3) and shape of arr2 = (3,) then if you check the shape from RHS to LHS you will find that arr1 = (3,2) and arr2 = (3,) so it indicates that they can be broadcasted together."""

#Types of Broadcasting:

"Scalar Broadcasting:"
m = np.array([10,20,30])
print("After scalar Broadcasting:")
print(m+10)

"Row-wise Broadcasting:"
n = np.full((3,3),5,dtype = 'int64')
print(n)

o = np.array([10,20,30])
print("After row-wise broadcasting:")
print(o+n)

"Column-wise Broadcasting:"
p = np.full_like(n,7,dtype = 'int64')
print(p)

q = np.array([[10],[20],[30]])
print("After Column-wise Broadcasting:")
print(p+q)

"Higher-Dimension Broadcasting:"
r = np.linspace(10,90,18,dtype = 'int64').reshape(2,3,3)
print("3-D array r is :")
print(r)

s = np.linspace(10,70,9,endpoint = False,dtype = 'int64').reshape(3,3)
print("Array to be broadcasted:")
print(s)

t =  r + s
print("Higher Dimension Broadcasting:")
print(t)

arr1 = np.linspace(10,50,9,dtype = 'int64').reshape(3,3)
print("Shape of arr1 is:",arr1.shape)
print(arr1)

#arr2 = np.array([[10,20,30,40]])   It can't be broadcasted together as we can't visualize into the original shape.
arr2 = np.array([[10,20,30]])
print("Shape of arr2 is :",arr2.shape)
print(arr1 + arr2)

arr3 = np.linspace(10,20,4,dtype = 'int64').reshape(4,1)
print(arr3)

arr4 = np.array([10,20,30])
print(arr3 + arr4)