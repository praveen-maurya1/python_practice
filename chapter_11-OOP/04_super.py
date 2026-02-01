#use of super() method

class Employee:
    name="raju"
    salary=2546
    def __init__(self):
        print("Constructor of Employee")
    def show(self):
        print(f"The name of employee is {self.name} and the salary of the emplyee is {self.salary}.")
class Coder(Employee):
    company="ITC"
    language="java"
    def __init__(self):
        super().__init__()
        print("Constructor of Coder") 
    def print_language(self):
        print(f"Ye sbki primary language hai re {self.language}")
class Programmer(Coder):
    def __init__(self):
        super().__init__() #agr hum chahte hai ki programmr ke sath sath uske parent class ka constructor bhi run ho to hum super().function_name() use krte hain
        print("Constructor of Programmer")
    def show_language(self):
        print(f"The name of employee is {self.name} and the language of the emplyee is {self.language}.")


# a=Employee()
b=Programmer()
# c=Coder()

# a.show()
# b.show()
# b.show_language()
# b.print_language()

