# a. Write a program to perform basic operations, indexing and slicing on
# arrays.

import array

arr=array.array("i",[1,2,3,4,5])

#indexing

print(arr[0])

#slicing

print(arr[0:3])

#basic operation

arr.insert(0,3)
arr.append(8)
arr.pop()
arr.reverse()

print(arr)