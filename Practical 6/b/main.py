from geometry import circleArea,squareArea

def pointyShapeVolume(x,y,squareBase):
    if squareBase:
        return 1/3*squareArea(x)*y
    return 1/3*circleArea(x)*y


print(pointyShapeVolume(5,2,True))



    