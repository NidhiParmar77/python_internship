# 1.1 Maximum number print
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Maximum Number :- ", max(lst))


# 1.2 Minimum Number print
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Minimum Number :- ", min(lst))


# 1.3 Sum of all numers in list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Sum of all Numebr :- ", sum(lst))


# 1.4 Average of list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# average = sum(lst) / len(lst)
# print("Average of all Numbers :- ", average)


# 1.5 Print even number in list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Even Numebr :- ")
# for i in lst:
#     if i % 2 == 0:
#         print(i)


# 1.6 Print Odd number in list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Odd Number :- ")
# for i in lst:
#     if i % 2 != 0:
#         print(i)


# 1.7 Reverse the list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# print("Reverse the list :- ", lst[::-1])



# 1.8 Remove the duplicate value in list
# lst = [10, 30, 21, 60, 41, 60, 33, 70, 81, 90, 51, 51]
# new_lst = []

# for num in lst:
#     if num not in new_lst:
#         new_lst.append(num)

# print("Before Removing the duplicate value :- ", lst)
# print("After Removing the duplicate value :- ", new_lst)


# 1.9 Sort the list in ascending order
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# lst.sort()
# print("List Ascending Order :- ", lst)


# 1.10 Sort the list in descending order
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# lst.sort(reverse=True)
# print("List Descending Order :- ", lst)


# 1.11 Search an element in list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# num = int(input("Enter a number :- "))

# if num in lst:
#     print(f"{num} is available in list")
# else:
#     print(f"{num} is not available in list")


# 1.12 Find second largest number in list
# lst = [10, 30, 21, 60, 41, 33, 70, 81, 90, 51, 51]
# lst.sort()
# print("Second largest number in list :- ", lst[-2])


# 1.13 Merge two list
# lst1 = [10, 20, 30, 40, 50]
# lst2 = [60, 70, 80, 90]
# new_lst = lst1 + lst2
# print("New List :- ", new_lst)

 
# 1.14 Find common values in list
lst1 = [10, 20, 30, 40, 50]
lst2 = [30, 40 ,50, 60, 70]
common = []

for i in lst1:
    if i in lst2 and i not in common:
        common.append(i)

print("Common Values :- ", common)