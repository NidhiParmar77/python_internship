# 4.1 create dictionary
# students = {
#     "A": 80,
#     "B": 90, 
#     "C": 70,
#     "D": 60
# }

# print(students)


# 4.2 find maximum and minimum values
# students = {
#     "A": 80,
#     "B": 90, 
#     "C": 70,
#     "D": 60
# }

# print("Maximum values :- ", max(students.values()))
# print("Minimum values :- ", min(students.values()))


# 4.3 find sum and average
# students = {
#     "A": 80,
#     "B": 90, 
#     "C": 70,
#     "D": 60
# }

# print("Sum of Marks :- ", sum(students.values()))
# average = sum(students.values()) / len(students)
# print("Average Marks :- ", average)


# 4.4 Reverse dictonary
# dict1 = {
#     "A": 80,
#     "B": 90, 
#     "C": 70,
#     "D": 60
# }

# reverse_dict =  dict(reversed(list(dict1.items())))

# print("Reversed dictonary :- ", reverse_dict)



# 4.5 remove duplicates 
# data = {
#     "A": 80, 
#     "B": 90,
#     "C": 80,
#     "D": 70,
#     "E": 90
# }

# unique = {}

# for key, value in data.items():
#     if value not in unique.values():
#         unique[key] = value

# print(unique)


# 4.6 Merge Dictonary
# data1 = {
#     "A": 80,
#     "B": 90,
#     "C": 70
# }

# data2 = {
#     "D": 85,
#     "E": 75,
#     "F": 97
# }

# data1.update(data2)

# print(data1)



# 4.7 find highest mark
# data = {
#     "A": 80,
#     "B": 90,
#     "C": 85,
#     "D": 78
# }

# highest = max(data.values())

# print("Highest Mark :- ", highest)



# 4.8 character frequency
text = "hello"

frequancy = {}

for char in text:
    if char in frequancy:
        frequancy[char] += 1
    else:
        frequancy[char] = 1

print(frequancy)