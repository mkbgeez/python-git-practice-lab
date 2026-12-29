def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]
    except KeyError:
        return "Student not found in the system"

grades = {"Alice": "A", "Bob": "B"}
print(get_grade(grades, "Alice"))
print(get_grade(grades, "Charlie"))