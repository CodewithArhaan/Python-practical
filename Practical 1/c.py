"""
c. Write a program to accept the SGPI from the user and print
corresponding grade based on the following:
d. SGPI Grade
e. 9.00 – 10.00 O
f. 8.00 – 8.99 A+
g. 7.00 – 7.99 A
h. 6.00 – 6.99 B+
i. 5.50 – 5.99 B
j. 5.00 – 5.49 C
k. 4.00 – 4.99 P
l. Below 4 F


"""

cgpa=float(input("Enter your cgpa:"))

if cgpa <=10.00 and cgpa >=9.00:
    print("O")

elif cgpa<=8.99 and cgpa>=8.00:
    print("A+")

elif cgpa<=7.99 and cgpa>=7.00:
    print("A")

elif cgpa<=6.99 and cgpa>=6.00:
    print("B+")

elif cgpa<=5.99 and cgpa>=5.50:
    print("B")

elif cgpa<=5.49 and cgpa>=5.00:
    print("C")

elif cgpa<=4.99 and cgpa>=4.00:
    print("P")

else:
    print("F")