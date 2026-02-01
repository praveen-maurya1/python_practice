# Write a class vector representing a vector of n dimensions. Overload the + and *
# operator which calculates the sum and the dot(.) product of them.

class Vector:
    def __init__(self, i, j,k):
        self.i = i
        self.j = j
        self.k = k
    def __str__(self):
        return f"{self.i}i+{self.j}J+{self.k}k"
    def __add__(self,vec):
        i=self.i+vec.i
        j=self.j+vec.j
        k=self.k+vec.k
        return Vector(i,j,k)
    def __mul__(self,vec):
        result=self.i*vec.i+self.j*vec.j+self.k*vec.k
        return result
    
    def show(self):
        print(f"Vector is {self.i}i+{self.j}j+{self.k}k")


a = Vector(2, 3,0)
b = Vector(2, 3, 5)

a.show()
b.show()

print(f"Addition :{a+b}")
print(f"Multiplication :{a*b}")
