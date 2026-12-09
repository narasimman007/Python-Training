python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]

common = []

for student in python_club:
    if student in ai_club:
        common.append(student)

print("Common Students:", common)
