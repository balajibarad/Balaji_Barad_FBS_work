#compound Intrest

p = float(input("Enter the principal amount:"))
r = float(input("Enter the rate of interest:"))
t = float(input("Enter the time in years:"))

# Calculate compound interest foloma
# Formula: CI = P * (1 + R/100)**T - P
compound_interest = p * (pow((1 + r / 100), t)) - p

# show the result
print("The compound interest is:", compound_interest)