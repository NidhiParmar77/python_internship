name = input("Enter your name :- ")
unit = int(input("Enter total elecrticity units :- "))

total = 0

if unit > 0 and unit <= 100:
    total = unit * 2
elif unit >= 101 and unit <= 200:
    total = unit * 3
elif unit >= 201 and unit <= 300:
    total = unit * 5
else:
    total = unit * 7

bill = total + 50

print("\nCustomer Name :- ", name)
print("Used Unit :- ", unit)
print("Total Bill :- ", bill)