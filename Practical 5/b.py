# b. Write a recursive function to print the factorial for a given number.

def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)

print(factorial(5))