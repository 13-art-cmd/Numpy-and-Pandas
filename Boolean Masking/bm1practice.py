import numpy as np 

a = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
print(a)
print("\n")

mask1 = a>70
print(mask1)
print("After filtering out the data:")
print(a[mask1])

#np.where
b = np.arange(10,100,9,dtype = 'int64').reshape(2,-1)
print(b)

b[0,4] = 3
print("Updated array b:")
print(b)

d = np.argmin(b)
print("Index of element with the smallest value:")   #Will print the index value of smallest element in the array
print(d)

e = np.argmax(b)     #Will print the index value odf the largest element in the array.
print("The index of element with largest value in the array:")
print(e)



c = np.where(b>67,90,80)   #Condition,value_if_true,value_if_false
print(c.reshape(-1,2))