import numpy as np
import pandas as pd

a = np.linspace(10,200,9,dtype = 'int64')
b = np.arange(10,100,10,dtype = 'int64')
print(a)
print("\n")
print(b)
print("\n")
print(b.reshape(3,3))
print("\n")
print(a.reshape(-1,3))
print("\n")

#Indexing of both above arrays
#Declaring a 2D array 
ay1 = np.linspace(30,4000,9,dtype = 'int64').reshape(3,3)
ay2 = np.full_like(ay1,3,dtype = 'int64')

print(ay1)
print("\n")
print(ay2)

print(ay1[2][2])
print(ay1[0,:])
print(ay1[:,2])

print(ay1[[2,2,2]])
print(ay1[[2,2,1],[1,1,1]])
print(ay1[[[2,2,2,2,2],[2,2,2,2,2]]])

m1 = np.mean(ay1,axis = 0).astype('int64')
m = np.mean(ay1)
print(m)
print("\n")
print(m1)

m2 = np.mean(ay1,axis = 1,keepdims = True).astype('int64')
print(m2)

#Median Kahani 
me = np.median(ay1)
print(me)

me1 = np.median(ay1,axis = 0,keepdims = True).astype('int64')
print(me1)

me2 = np.median(ay1,axis = 1,keepdims = True).astype('int64')
print(me2)

#Standard Deviation 
ay2[1][1] = 120
print(ay1)
std1 = np.std(ay2)
print(std1)