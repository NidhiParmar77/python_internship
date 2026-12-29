# 3.1 remove duplicate using set() 
# lst = [10, 20, 30, 40, 20, 60]

# st = set(lst)
# print("Set :- ", st)


# 3.2 set function add(), update(), remove(), discard(), len()
# st1 = {10, 20, 30, 40, 50}
# st2 = {80, 90}

# st1.add(60)
# st1.update(st2)
# st1.remove(30)
# st1.discard(20)
# print("Set :- ", st1)
# print("Length of set :- ", len(st1))


# 3.3 compare two students groups and find common student
# grp1 = {"A", "B", "C", "D"}
# grp2 = {"A", "F", "C", "E"}

# common_stud = grp1 & grp2
# print("Group 1 :- ", grp1)
# print("Group 2 :- ", grp2)
# print("Common students :- ", common_stud)


# 3.4 find unique students 
# stud = ["A", "B", "C", "A", "E"]
# unique_stud = set(stud)
# print("Unique Students :- ", unique_stud)


# 3.5 find common values using intersection and find unique values using union
# grp1 = {"A", "B", "C", "D"}
# grp2 = {"A", "F", "C", "E"}

# common = grp1.intersection(grp2)
# unique = grp1.union(grp2)

# print("Common Students :- ", common)
# print("Unique Students :- ", unique)


# 3.6 find difference between sets and find symmetric difference
# grp1 = {"A", "B", "C", "D"}
# grp2 = {"A", "F", "C", "E"}

# dif1 = grp1.difference(grp2)
# dif2 = grp2.difference(grp1)

# sym_dif = grp1.symmetric_difference(grp2)

# print("Group 1 differnce :- ", grp1)
# print("Group 2 differnce :- ", grp2)
# print("Symmetric differnce :- ", sym_dif)


# 3.7 check the subset
# grp1 = {"A", "B"}
# grp2 = {"A", "B", "C", "E"}

# result = grp1.issubset(grp2)

# print("grp1 is subset of grp2 :- ", result)


# 3.8 check the superset
# grp1 = {"A", "B"}
# grp2 = {"A", "B", "C", "E"}

# result = grp2.issuperset(grp1)

# print("grp2 is superset of grp1 :- ", result)


# 3.9 find sum without sum()
# st = {5, 3, 8, 6, 2, 9, 8}
# sum = 0

# for i in st:
#     sum += i

# print("Sum is :- ", sum)