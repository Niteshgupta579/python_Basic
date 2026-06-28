import math
x1=int(input("enter the first x1 axis:"))
x2 =int(input("enter the second x2 axis:"))
y1 =int (input("enter the first y1 axis:"))
y2= int(input('enter  the second y2axis:'))
differce_distance = math.sqrt((x1-x2)*(x1-x2)+(y1-y2)*(y1-y2))
print("the distance between to point is:",differce_distance)