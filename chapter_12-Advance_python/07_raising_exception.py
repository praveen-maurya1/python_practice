a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b == 0:
    raise ZeroDivisionError("oye ye program zero se devide krne ke liye nahi bna hai..")
else:
    print("the division of a/b is: ", int(a / b))
