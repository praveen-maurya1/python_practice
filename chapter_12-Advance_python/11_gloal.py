# function ke bahar ka variable global hota hai
a = 50


def myFunc():
    global a  # function ke andar ka variable local hota hai agr
    # use global bnana hai to global keyword ka use krna pdega
    a = 5

    print(a)


myFunc()

print(a)
