# 7.1 print numbers from 1 to 100 using a for loop
# for i in range(1, 101):
#     print(i)



# 7.2 print even numbers between 1 to 50
# for i in range(1, 51):
#     if i % 2 == 0:
#         print(i)



# # 7.3 print odd numbers between 1 to 50
# for i in range(1, 50):
#     if i % 2 != 0:
#         print(i)



# 7.4 print the multiplication table of a given number
# num = int(input("Enter a number :- "))

# for i in range(1, 11):
#     print(f"{num} X {i} = {num * i}")



# 7.5 calculate the sum of numbers from 1 to N
# n = int(input("Enter a number :- "))
# sum = 0

# for i in range(1, n + 1):
#     sum += i

# print("Sum of 1 to N number is :- ", sum) 



# 7.6 calculate the factorial of a number
# num = int(input("Enter a number :- "))
# factorial = 1

# for i in range(1, num + 1):
#     factorial *= i

# print("Factorial :- ", factorial)



# 7.7 reverse a number using a loop
# n = int(input("Enter a numebr :- "))

# for i in range(n, 0, -1):
#     print(i)



# 7.8 count the digits in a given number 
# n = input("Enter a number :- ")
# count = 0

# for i in n:
#     count += 1

# print("Total digits :- ", count)



# 7.9 print a star triangle pattern
# n = 5

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
    
#     for k in range(2 * i - 1):
#         print("*", end="")

#     print()



# 7.10 use break and continue in separate programs

# print("Using Break")
# for i in range(1, 10):
#     print(i)
#     if i == 3:
#         break

# print("\nUsing Continue")
# for i in range(1, 10):
#     print(i)
#     if i == 3:
#         continue



