# b. Create a file geometry.py to calculate base areas for shapes square and
# circle. In another file, write a function pointyShapeVolume(x, y,
# squareBase) that calculates the volume of a square pyramid if
# squareBase is True and of a right circular cone if squareBase is False. x
# is the length of an edge on a square if squareBase is True and the radius
# of a circle when squareBase is False. y is the height of the object. First
# use squareBase to distinguish the cases. Use the circleArea and
# squareArea from the geometry module to calculate the base areas.


def circleArea(r):
    return 3.14*r*r


def squareArea(s):
    return s*s


