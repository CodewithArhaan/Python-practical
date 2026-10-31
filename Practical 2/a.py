# a. Write a program to generate the Fibonacci series

n=int(input("Enter the number of terms:"))

def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-2)+fibonacci(n-1)

for i in range(n):
    print(fibonacci(i),end=" ")

