# Write a class “Calculator” capable of finding square, cube and square root of a
# number
import math
class Calculator:
    def __init__(self,n):
        self.n=n
    def sqr(self):
        # self.square=(self.n)*(self.n)
        # return self.square
        return (self.n)*(self.n)
    def cb(self):
        # self.cube=(self.n*self.n*self.n)
        # return self.cube
        return self.n ** 3
    def sqrRt(self):
        # self.squareRoot= math.sqrt(self.n)
        # return self.squareRoot
        return math.sqrt(self.n)

cal=Calculator(8)

print(f"Squre is {cal.sqr()}")
print(f"Cube is {cal.cb()}")
a=cal.sqrRt()
print(f"Squre Root is {a:.3f}")