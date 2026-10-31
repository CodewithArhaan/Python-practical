# b.Write a program to analyze dimensions and attributes of arrays

import numpy as np

arr=np.array([1,2,3,4,5])

#dimensions

print(arr.ndim)

#attribute
print(arr.shape)
print(arr.size)
print(arr.itemsize)
print(arr.dtype)