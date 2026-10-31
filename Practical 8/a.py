# a. Write a program to accept and pass radius to a function that returns area and circumference (using tuple).


# Area: πr*r 
 
# Circumference: 2πr


def Area(radius):
    return 3.14*radius*radius,2*3.14*radius    



area,circumference=Area(5)

print(area)
print(circumference)
