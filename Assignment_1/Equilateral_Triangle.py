# find equaliterial triangle 
side = float(input("Enter the value to the triangle: "))

# Square the side
square = side * side

# Multiply by approx value of √3 (1.732)
temp = 1.732 * square

# Divide by 4 to get area
area = temp / 4

print("Area of the equilateral triangle =", area)