'''
factorial(0)= 1 
factorial(1)= 1 
factorial(2)= 2 X 1 
factorial(3)= 3 X 2 X 1 
factorial(4)= 4 X 3 X 2 X 1 
factorial(5)= 5 X 4 X 3 X 2 X 1 
.
.
.
factorial(n)= n X n-1 X n-2 X...........X 3 X 2 X 1
factorial(n)= n * factorial(n-1) 

'''

def factorial(n):
    if n==1 or n==0: #base condition-->> ye condition function infinite loop me fasne se bachati hai
        return 1
    return n*factorial(n-1) # fuction calling itself jab tak ki input ki value ghat ke 1 ya 0 nahi ho jati

inp=int(input("Enter a number: "))

print(f"Factorial of {inp} is {factorial(inp)}")