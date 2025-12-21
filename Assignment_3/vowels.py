#2. Write a program to input any alphabet and check whether it is vowel or consonant.
ch = input("Enter an alphabet: ")

if ch in 'aeiou':
    print(f"{ch} is Vowel")
else:
    print("Consonant")
