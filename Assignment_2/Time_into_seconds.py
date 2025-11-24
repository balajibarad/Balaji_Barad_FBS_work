#convert the time entered in hh,min and sec into seconds

h = int(input("Enter hours: "))
m = int(input("Enter minutes: "))
s = int(input("Enter seconds: "))

# Convert hours to seconds
hrs = h * 3600

# Convert minutes to seconds
ms = m * 60

# Add all seconds
total = hrs + ms + s
#print the total seconds    
print("Total seconds =", total)