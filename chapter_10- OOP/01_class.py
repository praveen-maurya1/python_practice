class Employee:
    language = "english"  # This is class attribute
    salary = 158695200


harry = Employee()
harry.name = "Harry hare hare"  # This is instance attribute

print(harry.name, harry.language, harry.salary)

rohan = Employee()
rohan.name = "rohan das roro"
print(rohan.name, rohan.language, rohan.salary)

# Here name is instance attribute and salary and language are class attributes as they directly belongs to the class
