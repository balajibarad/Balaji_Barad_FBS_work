#Find the sum of three-digit number.

#take input
num=int(input("enter three-digit number :"))
temp = num

#seperate digits
d1 = num % 10           #348 % 10 =8
num = num // 10          #348 // =34

d2 = num % 10           #34 % 10= 4
num= num // 10          #34 // 10=3

d3 = num % 10            #3 % 10= 3
num = num // 10          #3 // 10=0 

sum = d1+d2+d3           #8+4+3=15

print(f'Addition of {temp} digits is{sum}')