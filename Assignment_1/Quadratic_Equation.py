#Find the roots of quadrtic equation

a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
c = float(input("Enter value for c: "))

#cal discriminant values
d = b*b - 4*a*c

#calculate the roots
root1 = (-b + (d**0.5)) / (2*a)
root2 = (-b - (d**0.5)) / (2*a)

#print the values
print("Root 1 =", root1)
print("Root 2 =", root2)