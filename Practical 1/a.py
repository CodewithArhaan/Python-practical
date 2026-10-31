# a. Write a program that asks the user to enter their name and their age.
# Print out a message addressed to them that tells them the year that
# they will turn 100 years old. 

from datetime import datetime

name=input("Enter your name:")
age=int(input("Enter your age:"))



current_year=datetime.now().year

age_100=current_year+(100-age)

print(f"{name} will turn 100 years old in year {age_100}")


