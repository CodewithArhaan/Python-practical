# a. Write a program to count the occurrences of a specific word in a file using regular expressions.


import re

f=open("file.txt","r")
text=f.read()
word=len(re.findall("hello",text))
print(word)
f.close()

