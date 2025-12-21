#4.Write a program to input all sides of a triangle and check whether triangle is valid or not
a = float(input('enter the 1 st angle='))
b = float(input('enter the 2 nd angle='))
c = float(input('enter the 3 rd angle='))

if(a+b>c and b+c>a and a+c>b):
    print(f"it is a valid traingle") 
else:
    print(f"this is not the vaid triangle")
