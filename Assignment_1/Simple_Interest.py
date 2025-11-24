#Simple intrest formula

#take principal amount,time in years and rate
principal = float(input("Enter the principal amount:"))
rate = float(input("Enter the rate of interest:"))
time = float(input("Enter the time:"))

# Calculate simple interest
simple_interest = (principal * rate * time) / 100

# Print the result 
print("The simple interest is:",simple_interest)