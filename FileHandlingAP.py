import numpy as np
# marks = np.array([92,39,44,65,32])
# np.save("marks.npy",marks)
# data=np.load("marks.npy")
# print(data)

#np.savetxt(filename,array)
marks=np.array([91,92,49,59,69])
np.savetxt("marks.csv",marks)
print(marks)

A=np.array([1,2,3],
           [4,5,6])
np.savetxt("data.csv",A)

data=np.loadtxt("data.csv",A)
print()















