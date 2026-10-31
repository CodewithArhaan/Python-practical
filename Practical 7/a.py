# a. Write a program that takes two lists and returns True if they have at least one common member

list1=[1,2,3,4,5]
list2=[10,20,30,5]

common_member=bool(set(list1) & set(list2))

print(common_member)
