amount = int(input("Enter amount: "))

notes2000 = amount // 2000
amount = amount % 2000

notes500 = amount // 500
amount = amount % 500

notes200 = amount // 200
amount = amount % 200

notes100 = amount // 100
amount = amount % 100

notes50 = amount // 50
amount = amount % 50

notes20 = amount // 20
amount = amount % 20

notes10 = amount // 10
amount = amount % 10

notes5 = amount // 5
amount = amount % 5

notes2 = amount // 2
amount = amount % 2

notes1 = amount

print("Minimum notes needed:")
print("2000 :", notes2000)
print("500  :", notes500)
print("200  :", notes200)
print("100  :", notes100)
print("50   :", notes50)
print("20   :", notes20)
print("10   :", notes10)
print("5    :", notes5)
print("2    :", notes2)
print("1    :", notes1)
