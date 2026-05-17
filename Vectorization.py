import numpy as np 

"""Vectorization means performing operations on arrays at once without using the for loop."""
"""Vectorization uses optimized C code internally."""
"""Thus, it consumes very less memory and operates faster and is reliable."""

#Traditional python loop
"""arr1 = np.linspace(10,100,dtype = 'int64')
print(arr1)

arr2 = np.array([1, 2, 3, 4])
arr3 = np.multiply(arr2,2)
print(arr3)"""

arr4 = np.arange(1000000)

"""sum = 0
for i in arr4:
    sum  += i
print(sum)"""


"""multiply = 1
for i in arr4:
    multiply += i*2
print(multiply) """

"""arr5 = np.multiply(arr4,2)
print(arr5)"""

"""for i in range(0,1000000):
    arr4[i] *= 2
print(arr4)"""

arr6 = np.sqrt(arr4).astype('int32')
print(arr6)

arr7 = np.array([])