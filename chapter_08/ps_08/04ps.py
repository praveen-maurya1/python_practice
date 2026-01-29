# Write a recursive function to calculate the sum of first n natural numbers.

def sumOfn(a):
    if a == 0:
        return 0
    sum=a+sumOfn(a-1)
    return sum

a =sumOfn(5)
print(a)