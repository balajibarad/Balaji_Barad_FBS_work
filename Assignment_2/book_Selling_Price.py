#WAP to calculate selling price of book based on cost price and discount.

cp = float(input("Enter cost price of the book: "))
discount = float(input("Enter discount percentage: "))

#Calculate discount amount
discount_amount = (cp * discount) / 100

#Subtract discount from cost price
sp = cp - discount_amount

print("Selling Price =", sp)
