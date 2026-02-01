class Employee:
    name="raju"
    salary=2546
    def show(self):
        print(f"The name of employee is {self.name} and the salary of the emplyee is {self.salary}.")
class Coder(Employee):
    company="ITC"
    language="java" 
    def print_language(self):
        print(f"Ye sbki primary language hai re {self.language}")
class Programmer(Coder):
    def show_language(self):
        print(f"The name of employee is {self.name} and the language of the emplyee is {self.language}.")


a=Employee()
b=Programmer()

# a.show()
b.show()
b.show_language()
b.print_language()

#multilevel inheritance
# employee  →  coder  →  programmer
