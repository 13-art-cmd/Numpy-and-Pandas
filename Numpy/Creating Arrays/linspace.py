import numpy as np

#to create array by entering the limits and besides that providing how many element you wanna have in your array.
#np.linspace(start, stop, num=50, endpoint=True, dtype=None)
a = np.linspace(1,10,1,dtype = 'float64')
print(a)
print(a.size)

#Both having differnce that linspace says how many number within the range you want and arange says  how many numbers you get at regular interval.
b = np.arange(1,10,2,dtype  ='int64')
print(b)

#On using linspace with reshape it will make it a 2-d array according to our needs.
#linspace works best with the reshape function to create an array of random numbers all just by providing the limits.
c = np.linspace(20,500,16,dtype = 'int64').reshape(4,4)
print(c)

#But always make sure that the number of elements you want in your array must be equal to the size of array declared in reshape.
d = np.linspace(1,200,6,endpoint =True,dtype = 'int64').reshape(3,2)
print(d)

e = np.linspace(1000,2000,10,endpoint = False,dtype = 'int64').reshape(5,2)
print(e)