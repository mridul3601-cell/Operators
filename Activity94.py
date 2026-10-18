students = {"John": 85, "Jayden": 72, "Emmett": 90, "Hunter": 65, "LeBron": 95}

total = 0
for score in students.values():
    total += score

print("Class Average:", total / len(students))

print("Highest Score:", max(students.values()))
print("Lowest Score:", min(students.values()))

name = input("Enter student name: ")
grade = students.get(name)

if grade is not None:
    print("Grade:", grade)
else:
    print("Student not found!")

