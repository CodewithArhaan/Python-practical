# a. Write a program to perform slicing, basic and advanced indexing on  NumPy arrays.

import numpy as np

arr=np.array([1,2,3,4,5])

#slicing
print(arr[0:3])

#basic indexing
print(arr[0])

#advance indexing

print(arr[[1,2]])
print(arr[arr>2])
