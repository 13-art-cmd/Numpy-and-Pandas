import numpy as np


#arange() is used to create an array with evenly spaced values within a given interval.
#It is creating only 1-d array and we can specify the start,stop,step and data type of the array.
#a = np.arange(start,stop,step,dtype='None')

a = np.arange(1,10,2,dtype='int64')
print(a)

b = np.arange(0,100) #You can also create an array with default size counting from 1 to 100 by just giving the stop value.
print(b)

#arange creates an array of 1-d but we can make n-d array by reshaping it.
#YOu can give range from any number to any number but be careful of the step value as it is going to be important in resizing of the arnage array.
c = np.arange(10,50,10,dtype = 'int64').reshape(2,2)
print(c)