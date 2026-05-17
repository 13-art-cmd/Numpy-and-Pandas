import numpy as np 

Standard = np.linspace(10,100,250,dtype = 'int64').reshape(50,5)
print(Standard)

print("\n")

Mean_Score = np.mean(Standard,axis=1,keepdims = True,dtype = 'int64')
print(Mean_Score)
print("\n")

#Find all students who have failed in atleast one subject 
Pass_Students = np.where(Standard<40,"fail","pass")
print(Pass_Students);

