# Create a class “Programmer” for storing information of few programmers
# working at Microsoft.

class Programmer:
    '''
    name = "praveen"
    role = "developer"
    salary = 250
    company = "tcs"
    '''
    def __init__(self,name,role,salary,company):
        self.name=name
        self.role=role
        self.salary=salary
        self.company=company
        print(f"I am creating the object")
    
    def getInfo(self):
        print(f"{self.name} is a programmer at {self.company} And his salary is {self.salary}. \nHe is {self.role}")


praveen=Programmer("Praveen","Developer",2500,"Microsoft")
praveen.getInfo()

naveen=Programmer("Naveen","CEO",250000,"GOOGLE")
naveen.getInfo()