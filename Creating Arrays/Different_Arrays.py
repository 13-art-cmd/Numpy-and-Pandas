import numpy as np

#Initializing different types of arrays
a = np.zeros((3,3),dtype = 'int32')
b = np.ones((3,3),dtype = 'int64')

print(a,'\n',b)

#All but any number of my choice
c = np.full((3,3),2)
print(c)
print('\n')

#Copy size using full_like
d = np.full_like(b,7)         #These both are different because in one we have given b array and in another we have given b matrix shape(i.e. (2,3))
e = np.full_like(b.shape,5)
print(d)
print('\n')
print(e)

#empty matrix, used to fill data later but for now there is some garbage value present in it.
f = np.empty((3,3))
print(f)

#To create arrays with regular intervals, you can use arange
g = np.arange(1,10)
print(g)
h = np.arange(2,20,2)
print(h)

#to create array by entering the numbers upto and giving how many elements we want in that array
i = np.linspace(1,10,3,dtype = 'int64')
print(i)

j = np.random.rand(3,3)  #This shall give us array of (3,3) with random values from 0 to 1
print(j)

k = np.random.randint(0,100,(5,5),dtype ='int64')
print(k)
