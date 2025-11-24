#WAP to calculate area of triangle and rectangle

# Area of Triangle
b = float(input("Enter base of triangle: "))
h = float(input("Enter height of triangle: "))

# formua of area of traingle
half = 0.5
triangle_area = half * b * h

print("Area of Triangle =", triangle_area)

# Area of Rectangle
l = float(input("Enter length of rectangle: "))
w = float(input("Enter width of rectangle: "))

rectangle_area = l * w

print("Area of Rectangle =", rectangle_area)
