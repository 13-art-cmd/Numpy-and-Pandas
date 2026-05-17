import numpy as np

data = np.genfromtxt("StudentPerformanceFactors.csv", delimiter=",", skip_header=1)

print(data.shape)
print(data.ndim)
print(data.itemsize)
print(data.size)

print(data[1:10])
print(data[:5])

print(data[[2,2,2,2],[1,1,1,1]])
print(np.median(data,axis = 1))


print(data[:,0])
mask = (data[:,0]>20)
print(data[mask])

mask = np.where(data[:,0]>20,0,1)
print(data[mask])

count1 = np.sum(data[:,0]>20)
print(count1)

print(np.max(data[:,0]))
print(np.min(data[:,0]))

print(data[:,1])

mask1 = np.where(data[:,1]>80)
print(data[mask1])
print(mask1)
mask2 = data[:,0]>20
print(data[mask2])
