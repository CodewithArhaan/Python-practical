# a. Write a function to check the input value is Armstrong and also write the function for Palindrome

n=int(input("Enter a number:"))
def Armstrong(n):
    power=len(str(n))

    total=sum(int(digit)**power for digit in str(n))

    if total==n:
        print(f"The input value {n} is armstrong")

    else:
        print(f"The input value {n} is not armstrong")


Armstrong(n)

def palindrome(n):

    num=str(n)
    if num[::-1]==num:
        print(f"The input value {n} is palindrome")

    else:
        print(f"The input value {n} is not  palindrome")

   


palindrome(n)
    