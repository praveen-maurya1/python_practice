class Employee:
    language = "python"  # This is class attribute
    salary = 158695200

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def __init__(self,name,salary,language): #_init_ constructor automatic call hota hai jb bhi object create hota hai
        self.name = name
        self.salary= salary
        self.language=language
        print("I am creating an object")    


harry = Employee("Harry hare hare",250000,"bhojpuri")
# harry.name="Harry hare hare"
print(harry.name,harry.language, harry.salary)

rohan= Employee("Rohan das roro",2500,"Haryanvi")
rohan.getInfo()