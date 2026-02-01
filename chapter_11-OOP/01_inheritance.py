class employee:
    company="ITC"
    name="raju"
    salary=2546
    def show(self):
        print(f"The name of employee is {self.name} and the salary of the emplyee is {self.salary}.")
    
class progrmmer(employee):
    company="google"
    language="python"
    def showLanguage(self):
        print(f"The name of employee is {self.name} and the language of the emplyee is {self.language}.")


a=employee()
b=progrmmer()

a.show()
b.showLanguage()

#upar single inhertance ka example hai