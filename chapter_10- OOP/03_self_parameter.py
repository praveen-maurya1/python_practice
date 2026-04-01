class Employee:
    language = "python"  # This is class attribute
    salary = 158695200

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod  # ye just niche ke function ko mark kar rha hai ki isko object ki jarurat nahin hai
    def greet():
        print("Good morning")


harry = Employee()
harry.language = "Kotlin"  # This is instance attribute
print(harry.language, harry.salary)
harry.greet()
harry.getInfo()  # equivalent to Employee.getSalary(harry)
# Employee.getInfo(harry)
