# Add a static method in problem 2, to greet the user with hello


# Write a class “Calculator” capable of finding square, cube and square root of a
# number
import math
class Calculator:
    def __init__(self,n):
        self.n=n
    def sqr(self):
        return (self.n)*(self.n)
    def cb(self):
        return self.n ** 3
    def sqrRt(self):
        return math.sqrt(self.n)
    @staticmethod
    def greet():
        print("Hello ji...")

cal=Calculator(8)

print(f"Squre is {cal.sqr()}")
print(f"Cube is {cal.cb()}")
a=cal.sqrRt()
print(f"Squre Root is {a:.3f}")
cal.greet()

