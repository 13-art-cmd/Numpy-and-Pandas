import numpy as np 
import pandas as pd


a = np.linspace(10,100,9,dtype = 'int64').reshape(3,3)
print(a)


read1 = pd.read_csv("Dataset1.csv")
print(read1)

data = {"Name":["Raj","Vishal","Santosh","Shivam","Vinayak"],
        "Enrollment":[78,79,80,81,82],
        "CGPA":[9,9.3,9.4,9.2,8.9]}
read2 = pd.DataFrame(data)
print(read2)