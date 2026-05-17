import numpy as np 

a = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
b = np.arange(10,60,5,dtype = 'int64').reshape(2,5)
h = np.array([[10,20,30],[40,90,60]])
print(h.shape)
print(h.size)
print("a matrix is :")
print(a)
print("\n")
print("b matrix is:")
print(b)
print("\n")


#Aggregation function include sum,min,max,argmin,argmax

c = np.sum(a)
print("The sum of all elements in a matrix is:")
print(c)

d = np.min(a)
print("the minimum value element of \"a\" matrix")
print(d)

e = np.max(a)
print("The maximum element of \"a \" matrix:")
print(e)

f = np.argmin(a)     #Print the index of the minimum element in the array
print(f)

g = np.argmax(a)    #Print the index of the maximum element in the array.
print(g) 

#We can also axis and keepdims in aggregate functions.
i = np.min(a,axis = 0,keepdims = True)  #According to column
print(i)

j = np.max(a,axis = 1, keepdims = True)  #According to row
print(j)

