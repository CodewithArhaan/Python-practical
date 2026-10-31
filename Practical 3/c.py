# c. Write a program to perform array aliasing and copying.

arr1=[1,2,3,4,5]


#aliasing
arr2=arr1

arr2[0]=68

print(arr1)


#copying

arr3=arr1.copy()
arr3.append(100)
print(arr3)
