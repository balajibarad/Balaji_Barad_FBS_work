#Convert distant given in feet and inches into meter and centimeter. 

feet = float(input("Enter feet: "))
inch = float(input("Enter inches: "))

# Convert everything to centimeters
total_cm = (feet * 30.48) + (inch * 2.54)

# Convert to meter and centimeter
meter = int(total_cm / 100)
cm = total_cm % 100

print("Meter:", meter)
print("Centimeter:", cm)
