import numpy as np 

arr1 = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
arr2 = np.arange(10,100,10,dtype = 'int64').reshape(3,3)
arr3 = np.full_like(arr1,7,dtype = 'int64')

print(arr1);print("\n")
print(arr2);print("\n")
print(arr3);print("\n")

#Firstly we will start with basic indexing
print(arr1[0])   #Printed the whole row at 0 Index.
print(arr1[0,2])  #32
print(arr2[2,1])  #80
print(arr1[1,2])   #66
print(arr2[2,2])  #90

#To print a specific row 
print(arr1[1,:])
print(arr2[2,:])

#To print a specific column
print(arr2[:,1])
print(arr1[:,2])

#To update a value
arr2[:,1] = 77
arr1[1,:] = 99

print(arr1);print("\n")
print(arr2)

#Now, let's move onto some fancy indexing that is used in ML
#This is where it starts to feel that numpy is ML ready.

arr3 = np.identity(3,dtype = 'int64')   #Syntax = np.identity(shape in one numeric value,dtype)
arr4 = np.identity(6,dtype = 'int64')
print(arr4)
print(arr3);print("\n")

print(arr1);print("\n");print(arr2)


arr1 = np.array([[ 10 ,21 ,32],
 [ 43 , 55 , 66],
 [ 77 , 88 ,100]])