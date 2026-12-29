# 7.1 modify list first and last element
# lst = [10, 20, 30, 40, 50]
# lst[0] = 14
# lst[-1] = 45

# print("After modify first and last element list :- ", lst)


# 7.2 create tuple and modify its element
# tp = (10, 20, 30, 40, 50) # tuple is immutable so we first convert it in list and then change the element
# lst = list(tp)
# lst[0] = 15
# tp1 = tuple(lst)

# print(tp1)


# 7.3 create string and modify one character
# name = "abc"
# name = "d" + name[1:]

# print(name)


# 7.4 compare assignment 
# when assign one list to another python does not create a new list. both variable refers same object
# a = [10, 20, 30, 40]
# b = a

# print("a :- ", a)
# print("b :- ", b)

# b.append(50)

# print("After add 50 in b")
# print("a :- ", a)
# print("b :- ", b)


# 7.5 copy()
# here copy() method creates a separate list. so changes in b can not affect a
# a = [10, 20, 30, 40]
# b = a.copy()

# print("a :- ", a)
# print("b :- ", b)

# b.append(50)

# print("After add 50 in b")
# print("a :- ", a)
# print("b :- ", b)


# 7.6 demonstrate nested shallow copy behaviour 
# in nested list the .copy() method can copy outer list not inner list that's why the 100 is appear in both but the value append only in b not in a.
a = [
    [10, 20],
    [30, 40]
]

b = a.copy()

print("Before modification :- ")
print("a :- ", a)
print("b :- ", b)

b[0][0] = 100
b.append([50, 60])

print("After modification :- ")
print("a :- ", a)
print("b :- ", b)
