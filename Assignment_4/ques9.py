#WAP to print all numbers in a range divisible by given number.
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
num = int(input("Enter divisor: "))

for i in range(start, end+1):
    if i % num == 0:
        print(i)