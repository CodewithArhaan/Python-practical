# a. Write a program that compares two dates (in DD/MM/YYYY format) and prints which one is earlier

from datetime import datetime

d1=input("Enter a date in dd/mm/yy format:")
d2=input("Enter a date in dd/mm/yy format:")

date1=datetime.strptime(d1,"%d/%m/%Y")
date2=datetime.strptime(d2,"%d/%m/%Y")

if date1>date2:
    print("Date 2 is earlier")

else:
    print("Date 1 is earlier")

