# b. Write a program to accept a number from the user and depending on
# whether the number is even or odd, print out an appropriate message
# to the user

number=int(input("Enter an number:"))

if number%2==0:
    print(f"{number} is even")
else:
     print(f"{number} is odd")