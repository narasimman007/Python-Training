roll_numbers = [101, 105, 102, 108, 103]

search = int(input("Enter roll number: "))

if search in roll_numbers:
    print("Position:", roll_numbers.index(search) + 1)
else:
    print("Not found")
