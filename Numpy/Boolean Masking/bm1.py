import numpy as np


#Boolean mask = array of True/False
#Use condition → get mask
#Apply mask → filter values
#Works for both 1D & 2D
#Can also modify values

a = np.linspace(1,10,8,dtype = 'int64')
print(a)

mask1 = a>4  #This is boolean masking
print(mask1)   #will print an array of boolean values which haven't satisfied the above condition
print(a[mask1].reshape(2,2))

b = np.arange(20,100,8,dtype = 'int64').reshape(2,5)
print(b)
print(b[b>36])  #We can directly give the data qualifting values.


c = np.zeros((3,3),dtype = 'int64')
print("\n")
print(c)

mask2 = (c==0)
print(mask2)   #Printed the masked boolean array in its original (3,3) shape
c[mask2] = 7   #Modified the value using a mask
print(c)

d = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
print(d)
mask3 = ((d>30) & (d>40))   #Using & operator say if both condition works or not.
d[mask3] = 50
print(d)

#array[condition] = Value

#Using or condition 
mask4 = ((d>43) | (d<77))
print(mask4)
d[mask4] = 77
print(d)

e = np.linspace(100,500,16,dtype = 'int64').reshape(4,4)
print(e)

#Pro tip = use np.where()
e = np.where(e>400,100,e)   #np.where(condition,value_if_true,value_if_false)
print(e)

f  = np.linspace(100,500,16,dtype = 'int64').reshape(4,-1)
print("\n")
print(f)

#np.where() - Will return new array
#whereas boolean masking returns original array.    
g = np.where(f>280,np.multiply(f,2),np.divide(f,2).astype('int64'))
print("\n")
print(g)