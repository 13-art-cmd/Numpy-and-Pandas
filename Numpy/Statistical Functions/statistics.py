import numpy as np 

a = np.linspace(1, 9, 9,dtype = 'int64').reshape(3,3)
e = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)

#Mean = sum of all values/no. of values present
b = np.mean(a)
print(a)
print("Mean of all values:")
print(b.astype('int64'))


c = np.mean(a,axis = 0).astype('int64')
print("Mean of columns:")  #We can also find mean of a specifi column and row by using axis parameter.
print(c)                                  #axis = 0 means we want to find mean of all columns and axis = 1 means we want to find mean of all rows.

d = np.mean(a,axis = 1).astype('int64').reshape(3,1)  #We can also reshape the output to make it more readable.
print("Mean of rows:")
print(d)

f = np.mean(e,keepdims = True).astype('int64')  #We can also use keepdims parameter to keep the dimensions of the output same as the input.
print("Mean of all values in e:")
print(e)
print(f)

#Median = middle value of the dataset after sorting it.
g = np.median(e)
print(g.astype('int64'))         #It will simply return the middle value of the dataset. If the number of values is even, it will return the average of the two middle values.

h = np.linspace(10,100,16,dtype = 'int64').reshape(4,4)
print(h)

i = np.median(h)
print("Median of  h:")
print(i.astype('int64'))

#We can also find median of a specific column and row by using axis parameter.

j = np.median(h,axis = 0,keepdims = True).astype('int64')
print("Median of columns in h:")
print(j)

k = np.median(h,axis = 1).astype('int64')    #Not keeping the same dimension as array h is defined in 2d but we can also reshape it to make it more readable.
print("Median of rows in h:") 
print(k)

#Standard Deviation of an array
#It tells how spread out the data is from the mean.
#Low std  = Values are close to mean values
#High std = values are widely spread 

l = np.std(a)
print(l)


marks = np.linspace(40,100,9,endpoint = True,dtype = 'int64').reshape(3,3)
print(marks)

m1 = np.std(marks,axis = 0)
print(m1)

m2 = np.std(marks,axis = 1,keepdims = True)
print(m2)

#Important parameter - ddof(Delta degree of freedoms)

m3 = np.std(marks,ddof = 2,keepdims = True)    #You can set ddof values according to you.
print(m3)

#ddof = 0,population standard deviation.
#ddof = 1,sample standard variance


#Varaince = Square of Deviation
m4 = np.var(marks)
print(m4)

stda = np.std(a,keepdims = True)
print(stda)
m = np.var(a,keepdims = True)
print(m)







