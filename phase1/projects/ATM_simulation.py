balance = 5000

while True:
    print("\n===== ATM =====")
    print("1. Check Balance")
    print("2. Deposite Money")
    print("3. Withdraw Money")
    print("4. Exit")

    ch = int(input("Enter your choice :- "))

    if ch == 1:
        print("Balance :- ", balance)

    elif ch == 2:
        amount = int(input("Enter amount to deposite :- "))

        if amount <= 0:
            print("Enter valid amount")
        else:
            balance += amount
            print(f"You can deposite {amount} Rs.")
            print("Updated Balance :- ", balance)

    elif ch == 3:
        amount = int(input("Enter amount to withdraw :- "))

        if amount < 0:
            print("Enter valid amount")
        elif amount > balance:
            print("Insufficient Balance")
        else:
            balance -= amount
            print(f"You can withdraw {amount} Rs.")
            print("Updated Balance :- ", balance)

    elif ch == 4:
        print("Thank you for Visit ATM")
        break

    else:
        print("Please!! Enter valid choice...")