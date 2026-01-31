class Employee:
    language = "python"  # This is class attribute
    salary = 158695200


harry = Employee()
harry.language = "Kotlin"  # This is instance attribute
print(harry.language, harry.salary)
