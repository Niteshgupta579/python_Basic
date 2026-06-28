import math
def circle_status(radius):
    area =math.pi*radius**2
    circumfernce =2*math.pi*radius
    return area,circumfernce
    
radius =  34
ans= circle_status (radius)
print("the area of circle and circumference is",ans)