# 1.Write a program to check if the given number is positive or negative.

num = float(input('enter the nuber to find positive or negative = ')) #take input from user


if(num > 0):                                                      #check condition for positive 
    print(f'{num} is positive number')
elif(num==0):                                                    #condition for netural
    print(f'{num} is netural number')
else:        
    print(f'{num} is negative number')                            #condition for negative


        