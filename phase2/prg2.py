# 2.1 Create and access tuples
# tp = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
# print(tp)

# print("First Element in tuple :- ", tp[0])
# print("Last Element in tuple :- ", tp[len(tp)-1])


# 2.2 Positive and Negative indexing ans slicing 
# tp = (10, 20, 30, 40, 50, 60, 70, 80, 90)
# print("Third element in tuple :- ", tp[2])
# print("Second last element :- ", tp[-2])
# print("tuple element using slicing :- ", tp[2:6:2])


# 2.3 tuple function len(), max(), min(), sum(), count(), index()
# tp = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
# print("Length of tuple :- ", len(tp))
# print("Maximum number :- ", max(tp))
# print("Minimum number :- ", min(tp))
# print("sum of all number :- ", sum(tp))
# print("Count of 30 :- ", tp.count(30))
# print("Index of 50 :- ", tp.index(50))


# 2.4 concatenate two tuples
# tp1 = (10, 20, 30, 40, 50)
# tp2 = (40, 50, 60, 70, 80)
# new_tp = tp1 + tp2
# print("New tuple :- ", new_tp)


# 2.5 concatenate two tuples
# tp1 = (10, 20, 30, 40, 50)
# tp2 = (40, 50, 60, 70)
# tp3 = (80, 90, 60)
# new_tp = tp1 + tp2 + tp3
# print("New tuple :- ", new_tp)


# 2.6 Convert tuple to list
# tp = (10, 30, 50, 20, 70)
# lst = list(tp)
# lst.append(90)
# print("Tuple :- ", tp)
# print("List :- ", lst)


# 2.7 Convert list to tuple
# lst = [40, 20, 50, 60, 40]
# tp = tuple(lst)

# print("List :- ", lst)
# print("Tuple :- ", tp)


# 2.8 Modify tuple using list conversion
tp = (10, 20, 30, 40, 50)
lst = list(tp)

lst.append(60)
lst.remove(50)

new_tp = tuple(lst)
print("Modified Tuple :- ", new_tp)