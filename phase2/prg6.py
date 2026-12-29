# 6.1 create nested dictionary student records and print
# datas = {
#     1: {
#         "id": 101,
#         "name": "abc",
#         "age": 21,
#         "marks": {
#             "python": 85,
#             "java": 90
#         }
#     },
#     2: {
#         "id": 102,
#         "name": "xyz",
#         "age": 20,
#         "marks": {
#             "python": 80,
#             "java": 95
#         }
#     },
#     3: {
#         "id": 103,
#         "name": "def",
#         "age": 21,
#         "marks": {
#             "python": 95,
#             "java": 89
#         }
#     }
# }

# print(datas)

# for data in datas.values():
#     print("Name :- ", data["name"])
#     print("Marks :- ", data["marks"])


# 6.2 create nested list and print record

# data = [
#     ["abc", 85, 90],
#     ["def", 95, 87],
#     ["xyz", 82, 88]
# ]

# print(data)



# 6.3 calculate row totals
# data = {
#     1: {
#         "id": 101,
#         "name": "abc",
#         "age": 21,
#         "marks": {
#             "python": 85,
#             "java": 90
#         }
#     },
#     2: {
#         "id": 102,
#         "name": "xyz",
#         "age": 20,
#         "marks": {
#             "python": 80,
#             "java": 95
#         }
#     },
#     3: {
#         "id": 103,
#         "name": "def",
#         "age": 21,
#         "marks": {
#             "python": 95,
#             "java": 89
#         }
#     }
# }

# for dt in data.values():
#     total = sum(dt["marks"].values())
#     print("Name :- ", dt["name"])
#     print("Total Marks :- ", total)


# 6.4 update/add record in nested list
# lst = [
#     ["abc", 85, 90],
#     ["def", 95, 87],
#     ["xyz", 82, 88]
# ]

# lst.append(["pqr", 89, 78])
# lst[0][1] = 99
# lst[1][0] = "hello"
# print(lst)


# 6.5 update/add record in nested dictionary
# data = {
#     1: {
#         "id": 101,
#         "name": "abc",
#         "age": 21,
#         "marks": {
#             "python": 85,
#             "java": 90
#         }
#     },
#     2: {
#         "id": 102,
#         "name": "xyz",
#         "age": 20,
#         "marks": {
#             "python": 80,
#             "java": 95
#         }
#     }
# }

# data[3] = {
#     "id": 103,
#     "name": "def",
#     "age": 21,
#     "marks": {
#         "python": 98,
#         "java": 89
#     }
# }

# data[1]["name"] = "hello"
# data[2]["marks"]["python"] = 99
# print(data)


# 6.6 find highest total
lst = [
    ["abc", 85, 90],
    ["def", 95, 87],
    ["xyz", 82, 88]
]

highest = 0

for lt in lst:
    total = sum(lt[1:])
    highest = max(highest, total)

print("Highest Total :- ", highest) 