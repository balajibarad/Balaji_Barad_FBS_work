#3.Write a program to input angles of a triangle and check whether triangle is valid or not

num1= float(input('enter the 1 st angle='))
num2= float(input('enter the 2 nd angle='))
num3= float(input('enter the 3 rd angle='))

if(num1+num2+num3 == 180):
    print(f"it is a valid traingle") 
else:
    print(f"this is not the vaid triangle")
