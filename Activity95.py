scores = {
    "John": 85,
    "Sarah": 92,
    "Mike": 78,
    "Emma": 95
}

average = sum(scores.values()) / len(scores)
highest = max(scores, key=scores.get)

print("Class average:", average)
print("Highest score:", highest, scores[highest])

name = input("Enter student name: ")

if name in scores:
    print("Student score:", scores[name])
else:
    print("Student not found")