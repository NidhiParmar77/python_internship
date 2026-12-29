n = int(input("Enter number of product :- "))

total = 0

for i in range(n):

    print(f"Product : {i+1}")

    name = input("Enter Product Name :- ")
    quantity = int(input("Enter Quantity :- "))
    price = int(input("Enter Price :- "))

    subtotal = quantity * price

    total += subtotal

if total >= 10000:
    discount = total * 0.15

elif total >= 5000:
    discount = total * 0.10

elif total >= 2000:
    discount = total * 0.05

else:
    discount = 0

final_bill = total - discount

print("\n---- Shopping Bill ----")
print("Total Amount :- ", total)
print("Discount :- ", discount)
print("Total Bill :- ", final_bill)