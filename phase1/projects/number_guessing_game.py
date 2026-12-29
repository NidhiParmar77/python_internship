import random

random_nm = random.randint(1, 100)

print(random_nm)
attempt = 0

while True:

    num = int(input("Enter a numebr :- "))

    if num > random_nm:
        print("The number is Big")
        attempt += 1

    elif num < random_nm:
        print("The number is small")
        attempt += 1

    elif num == random_nm:
        print("The number is correct")
        print(f"You can guess number in {attempt} attempts.")
        break

    else:
        print("Enter valid value")