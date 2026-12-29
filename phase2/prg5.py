# 5.1 Generate Ranges
# num = [i for i in range(1, 11)]
# print(num)


# 5.2 even odd numbers
# n = int(input("Enter a number :- "))
# nums1 = [i for i in range(1, n + 1) if i % 2 == 0]
# print("Even Numbers :- ", nums1)

# nums2 = [i for i in range(1, n) if i % 2 != 0]
# print("Odd Numbers :- ", nums2)



# 5.3 Square and Cube
# n = int(input("Enter a number :- "))
# sqr = n * n
# cb = n * n * n
# print("Square :- ", sqr)
# print("Cube :- ", cb)


# 5.4  filter Values
# numbers = [10, 30, 50, 70, 20, 80, 40, 90]

# result1 = [i for i in numbers if i > 50]
# print("Numbers that Greater than 50 :- ", result1)

# result2 = [i for i in numbers if i < 50]
# print("NUmbers that Less than 50 :- ", result2)



# 5.5 Convert words into uppercase
# words = ["hello", "world", "india"]
# result = [word.upper() for word in words]
# print(result)



# 5.6 extract vowels
# stmt = input("Enter any Statement :- ")
# vowels = [i for i in stmt if i.lower() in "aeiou"]
# print("Vowels in stmt :- ", vowels)



# 5.7 remove empty string
# lst = ["hello", "", "world"]
# result = [i for i in lst if i != ""]
# print("After remove empty string list :- ", result)