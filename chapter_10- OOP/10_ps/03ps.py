# Create a class with a class attribute a; create an object from it and set ‘a’
# directly using ‘object.a = 0’. Does this change the class attribute?

class Demo:
    a=9


object = Demo()
print(f"Class attribute {object.a}")
object.a = 0 #instance attribute is set here ,
print(f"Instance attribute {object.a}")

'''
aapko lgega ki class attribute change ho gya but esa nahi hota hai
class attribute change nahi hua hota hai 
blki ek instance attribute set ho jata hai
'''
print(f"Class attribute {Demo.a}")