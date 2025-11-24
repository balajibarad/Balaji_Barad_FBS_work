num = 123  

# remove  digits
a = num // 100          # hundreds digit
b = (num // 10) % 10    # tens digit
c = num % 10            # ones digit

# Reverse the number
rev = (c * 100) + (b * 10) + a

print("Original number =", num)
print("Reversed number =", rev)
