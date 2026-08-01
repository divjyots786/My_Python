import numpy as np
# A = np.array([10,20,30,40])
# print(A.shape)

# a = np.array([[10,20,30],   
#              [40,50,60]])
# print(a.shape)

# b=np.array([[1],
#             [2],
#             [3],
#             [4]])

# # print(b.shape)
# a = np.array([1,2,3,4,5,6]) #conversion of 1d array into 2d array
# print(a.reshape(2,3))


# Ravel & Flatten Method #main use is conversion of 2d array into 1d array 
#Ravel Method(change in both copy and original value )
# import numpy as np

# a = np.array([[10, 20],
#               [30, 40]])

# b = a.ravel()   # ravel() returns a view (not copy)
# b[1] = 999      # change in b reflects in a

# print(a)
# print(b)
 

#Flatten Method (copy ch change aanda hai)

import numpy as np


# a = np.array([[10, 20],
#               [30, 40]])

# print(a.T)

# # HSTACK
# A=np.array([1,2,3])
# B=np.array([4,5,6])
# print(np.hstack((A,B)))

#VSTACK
# A=np.array([1,2,3])
# B=np.array([4,5,6])
# print((np.vstack(A,B)))

import numpy as np

# A = np.array([1,2,3])
# B = np.array([4,5,6])
# C = np.array([8,9,10])

# print(np.vstack((A, B ,C )))

# A=np.array([10,20,30,40,50,60])
# # print(np.split(A,3))


# b=A.view()
# print(b)
# b[0]=100
# print(A)
# print(b)

#COPY METHOD (it acts like flatten method , change only in copy)

a= np.array([1,2,3,4,5])
b= a.copy()
print(b)
b[0]=123
print(a)
print(b)