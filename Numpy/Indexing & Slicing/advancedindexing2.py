import numpy as np 

arr1 = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
arr2 = np.full_like(arr1,7,dtype = 'int64')
arr3 = np.arange(10,100,10,dtype = 'int64').reshape(3,3)

print(arr1);print(arr2);print(arr3)

#It is slightly difficult to understand as the square brackets no.changes and the value changes the whole index is shifted the there is different output.
#Observe the patterns clearly.

arr4 = np.array([10,20,30,40,50,60,70,80,90,100])
"""print(arr4[[3,5,8],[4,7,2]]) this will not work as array is 1-D, but 2 were indexed"""
print(arr4[[2,9,9]]) 

print("\n")

"""Basically it access the particular element and makes an array with the help of outer [] boxes."""
print(arr1[[2,2,2,2],[1,1,1,1]])
print(arr1[[2,2,2,2],[1,2,1,2]]) #If we have two square brackets then the result be [2,1],[2,2],[2,1],[2,2]


print("\n")
print(arr1[[2,2,2,2]]) #It had given me a 2-D array.
print("\n")

print(arr1[[[2,2,2,2],[1,2,1,2]]])
print("\n")
print("Hello")
print(arr1[[[1,1,1,1],[0,1,0,1]]])
print("NNNN")
print(arr1[[[1,1,1,1],[0,0,0,0]]])   
print("\n")
print(arr1[[[0,0,0,0],[1,1,1,1]]])  #This is opposite of above one, now it will printing 2nd row completely instead of the 1st row.
print("\n")
print(arr1[[[1,2,1,2],[0,1,0,2]]])

"""print(arr1[2,2,2,2])""" #this will not work because it is a 2-d array but 4 inex were given 
print(arr1[[0,2,2,2]])
print(arr1)              #It will print me the whole row in 2-d array
"""[[ 10  21  32]
 [ 77  88 100]
 [ 77  88 100]
 [ 77  88 100]]"""

print(arr1[[1,2],[0,1]])   #it will check me an array like
"""[43  88]"""

print(arr1[[2,2,2,2],[1,1,1,1]])

"""1> Square brackets creating the differnce.
   2> Index value given upto a number is also creating difference."""
print("\n")

#Restart
array1D = np.arange(0,20,2,dtype = 'int64')
print("the array1D:")
print(array1D)

array2D = np.linspace(10,50,9,dtype = 'int64').reshape(3,3)
print("The array2D:")
print(array2D)

array3D = np.linspace(20,75,18,dtype = 'int64').reshape(2,3,3)
print("The array3D:")
print(array3D)

#Operations on 1D array
print(array1D[2])
print(array1D[[1,2,3,9]])  #[2 4 6 18] 
"""print(array1D[[2,3,4],[8,9,5]])""" #this is not 2-d array
#Conclusion = only one square bracket allowed.

print("\n")

#Operatons on 2D array
print(array2D[2,1])
print(array2D[[2,1]]) #It gived me only rows why because there is no comma separated indexing after [2,1]
print(array2D[[2,2],[1,1]])  #Now it has index values and it will coordinate one value with 2,1 and another also 2,1
print(array2D[[2,2,2]])    #It will print third row 3 times
print(array2D[[2,1,1],[1,1,0]])
print(array2D[[2,2,2,2]])   #it will give me an array with 4 times 3rd row
print(array2D[[2,2,2,2],[1,1,1,1]])  #it gived me array with matching index of [2,1] four times.
print(array2D[[2,2,1,1,1]])
print(array2D[[1,2,2,1,2],[0,0,0,1,1]])
#AS much as we want we increase the index.

print("Hello")

#Real part
print(array2D[[[2]]])
print("\n")
print(array2D[[[2],[1]]])   #It printed the 2 row and 3 row individually
print("\n")
print(array2D[[[2,2]]])
print("\n")
print(array2D[[[1,1],[2,1]]])
print("\n")
print(array2D[[[2,2,2]]])
print("\n")
print(array2D[[[2,2,2],[0,1,2]]])
print("Go")
print(array2D[[[2,2,2,2,1,1,0,0]]])   #It will simply print the row index after row index even if you provide comma separated index.
print(array2D[[[1,1,1,1],[0,0,0,0]]])
print(array2D[[[1,1,2,2],[0,0,0,2]]]) #Printing the indices one after another clearly.


#Pro Tip = np.ix() function.
print(arr2[np.ix_([0, 2], [1, 2])])
print(array2D[np.ix_([2,2,2,2])])
print("\n")
print(array2D[np.ix_([2,2,2],[1,1,1])])
print(array2D[[2,2,2],[1,1,1]])
print(array2D[np.ix_([1,2,1],[0,1,1])])  #It maps each element from i to j [] matrix like ex = 2->1,1,1 , 2->1,1,1 , 2->1,1,1.
"""print(array2D[[1,1,1,],[1,2,2],[1,1,1]]) this can't be run as array is 2D and 3 indexes were given"""
print(array2D)
print(array2D[np.ix_([2,2,2,2],[0,1,2,0])])
print("Hello world")
print(array2D[np.ix_([1,2,1],[0,1,2])])     #Maps each row with column like a double for loop 

