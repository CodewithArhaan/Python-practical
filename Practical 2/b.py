# b. Write a program to accept a number from the user display sum of
# its digits.

number=input("Enter a number:")
total=0
for i in number:
    total=total+int(i)

print(f"The sum of {number} is {total}")



