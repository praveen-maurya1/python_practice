#  Write __str__() method to print the vector as follows:
#  7i + 8j +10k
# Assume vector of dimension 3 for this problem.



class Complex:
    def __init__(self, i,j, k):
        self.i = i
        self.j = j
        self.k = k

    def __str__(self):  # object ko string me kaise dikhana hai, ye define karta hai.
        return f"{self.i}i + {self.j}j + {self.k}k"
        # Jab bhi tum object ko print karte ho, Python internally ye method call karta hai.

    def __add__(self, n):
        return Complex(self.i + n.i, self.j + n.j,self.k + n.k)



c1 = Complex(2, 5,9)
c2 = Complex(3, 4,8)


print(f"Addition : {c1 + c2}")


