def slope_calculator(point1, point2):   
    x1,y1 = point1
    x2,y2 = point2

    if x2 - x1 == 0:
        return "Undefined (vertical line)"
    slope = (y2-y1)/(x2-x1)
    return slope

print("                      Slope Calculator                      ")
print("------------------------------------------------------------")

x1 = float(input("\nEnter x-coordinate of Point 1: "))
y1 = float(input("Enter y-coordinate of Point 1: "))
x2 = float(input("Enter x-coordinate of Point 2: "))
y2 = float(input("Enter y-coordinate of Point 2: "))

point1 = (x1,y1)
point2 = (x2,y2)

print("Slope of",point1,"&",point2,"is:",slope_calculator(point1, point2))