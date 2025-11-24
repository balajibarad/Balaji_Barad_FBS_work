#program to find quotient and reminder.

#take input for numerator and denominator
numerator=float(input("Enter the numerator:"))
denominator=float(input("Enter the Denominator: "))

quotient = numerator // denominator #to find quotient
remainder = numerator % denominator #to find remainder

#print the quotient and remainder
print("The Quotient ",quotient)
print("The Remainder",remainder)
