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

'''Types of vectorizeed operations: Arithmetic, Conditional, Mathematical , Boolean Vectorization'''
"""UFuncs are important part of vectorization as they power up the speed of calculations"""

#1: Arithmetic operations
arr7 = np.arange(0,625,25,dtype = 'int64').reshape(5,-1)
print(arr7)
print("\n")
arr8 = np.linspace(10,100,25,endpoint = False,dtype = 'int64').reshape(5,-1)
print(arr8)

print(arr7 * arr8)
print("\n")

#2 : Conditional Vectorization
arr9 = np.linspace(80,190,24,dtype = 'int64').reshape(-1,4)
arr10 = np.linspace(40,150,36,dtype = 'int64').reshape(-1,4)

print(arr9)
print("\n")
print(arr10)

print("\n")
arr11 = np.where(arr9>138,10,5)
print(arr11)

#3 :Mathematical functions
arr12 = np.sqrt(arr9).astype('int64')
print("\n")
print(arr12)

print("\n")

arr13 = np.log(arr10).astype('float32')
print(arr13)

#4 : Comparison type 
arr14 = np.array([10,20,30,12,131,45,67,32,61,89])
mask = arr14>54  #Will print array in true or false.
print(mask)

arr15 = np.array([5,10,15,20])
pr1 = np.multiply(arr15,3)
pr2 = np.add(arr15,5)
pr3 = np.sum(arr15>12)
pr4 = np.where(arr15>12,100,200)

print(pr1)
print("\n")
print(pr2)
print("\n")
print(pr3)
print(pr4)

arr20 = np.array([2, 7, 12, 25, 30])

# 1. Square all elements
# 2. Find elements divisible by 5
# 3. Replace elements < 10 with 0, others keep same
# 4. Count how many elements > 15

pr5 = np.pow(arr20,2)
pr6 = np.sum(arr20%5 == 0)
pr7 = np.where(arr20<10,0,arr20)
pr8 = np.sum(arr20>15)

print("\n")
print(pr5)
print(pr6)
print(pr7)
print(pr8)

a = np.linspace(10,30,9,endpoint = False,dtype = 'int64').reshape(3,3)
print("\n")
print("a:")
print(a)

b = np.linspace(12,40,9,dtype = 'int64').reshape(3,3)
print("\n")
print("b:")
print(b)
print("\n")

c = np.matmul(a,b)
d = np.add(a,2)
e = np.subtract(b,10)
f = np.pow(b,3)
g = np.divide(a,5).astype('int64')
h = np.remainder(a,9).astype('int64')
i = np.sqrt(a).astype('int64') 
j = np.log(b)

print(c)
print("\n")
print(d)
print("\n")
print(e)
print("\n")
print(f)
print("\n")
print(g)
print("\n")
print(h)
print(print("\n"))
print(i)
print("\n")
print(j)
