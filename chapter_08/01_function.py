#function
def greet():
    print("Hello babu")

#function call
greet()

#fuction with arguments
def greet(name,ending):
    print(f"Hello {name} {ending}")

greet("praveen","Thank you")

#function with return statment
def avg(a,b,c):
    d=(a+b+c)/3
    return d

a=avg(5,6,9)
print(round(a,3))#point ke baad 3 digit tak hi print karega 
print(f"{a:.3f}")#point ke baad 3 digit tak hi print karega 




