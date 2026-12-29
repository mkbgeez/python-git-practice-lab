grades = {"John": "A", "Sara": "B", "Musa": "A"}
inverted = {}

for student, grade in grades.items():
    inverted.setdefault(grade, []).append(student)

print(inverted)  # {"A": ["John", "Musa"], "B": ["Sara"]}