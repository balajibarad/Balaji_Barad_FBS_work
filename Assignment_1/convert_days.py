#wap to convert days into years,weeks,and days

#take input as a number of days
days = int(input("Enter number of days: "))

#convert years weeks and remaning days
years = days // 365
weeks = (days % 365) // 7
remaining_days = (days % 365) % 7

#print the years and weeks and days
print("Years:", years)
print("Weeks:", weeks)
print("Days:", remaining_days)