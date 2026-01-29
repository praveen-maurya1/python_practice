# Write a program using functions to find greatest of three numbers.


def findGreatest(a, b, c):
    if a > b and a > c:
        #print(f"{a} is greatest !")
        return a
    elif b > a and b > c:
        #print(f"{b} is greatest !")
        return b
    elif c > a and c > b:
        #print(f"{c} is greatest !")
        return c


a = findGreatest(5, 3, 6)
# print(f"{a} is greatest !")
print(a)


"""
agr hum function me kuchh return nahi denge to wo output  me none bhi dega
"""