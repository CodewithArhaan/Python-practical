# a. Write a program to compute number of characters and words in a string

text=input("Enter a string:")

string=text.replace(" ","")

character=len(string)

words=len(text.split(" "))



print(f"The number of characters in {text} is {character} and words are {words} ")

