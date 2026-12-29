name = input("Enter your Name :- ")
roll_no = int(input("Enter Roll Number :- "))
sub1 = int(input("Enter subject 1 mark :- "))
sub2 = int(input("Enter subject 2 mark :- "))
sub3 = int(input("Enter subject 3 mark :- "))
sub4 = int(input("Enter subject 4 mark :- "))
sub5 = int(input("Enter subject 5 mark :- "))

total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = total / 500 * 100

if sub1 < 35 or sub2 < 35 or sub3 < 35 or sub4 < 35 or sub5 < 35:
    grade = "F"
elif percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "E"

print("\nName :- ", name)
print("Roll No :- ", roll_no)
print("Subject 1 Mark :- ", sub1)
print("Subject 2 Mark :- ", sub2)
print("Subject 3 Mark :- ", sub3)
print("Subject 4 Mark :- ", sub4)
print("Subject 5 Mark :- ", sub5)
print("Total :- ", total)
print("Percentage :- ", percentage)
print("Grade :- ", grade)