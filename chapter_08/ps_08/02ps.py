#Write a python program using function to convert Celsius to Fahrenheit

'''
Fahrenheit=(Celsius×9/5​)+32
'''

def celTofarh(a):
    fahrenheit=(a*9/5)+32
    return fahrenheit
a = celTofarh(9)
print(a)