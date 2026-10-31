# c. Write a Python program to read last n lines of a file


f=open("c.text","r")
n=int(input("Enter the last number of lines to read:"))
lines=f.readlines()
print("".join(lines[-n:]))