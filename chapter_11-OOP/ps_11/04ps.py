# . Write a class ‘Complex’ to represent complex numbers, along with overloaded
# operators ‘+’ and ‘*’ which adds and multiplies them


class Complex:
    def __init__(self, i, r):
        self.i = i
        self.r = r

    def __str__(self):  # object ko string me kaise dikhana hai, ye define karta hai.
        return f"{self.r} + {self.i}i"
        # Jab bhi tum object ko print karte ho, Python internally ye method call karta hai.

    def get_complex(self):
        print(f"Complex Number is {self.r}+{self.i}i")

    def __add__(self, n):
        return Complex(self.i + n.i, self.r + n.r)

    def __mul__(self, n):
        real = self.r * n.r - self.i * n.i
        imag = self.r * n.i + self.i * n.r
        return Complex(imag, real)


c1 = Complex(2, 5)
c2 = Complex(3, 4)

c1.get_complex()

print(f"Addition : {c1 + c2}")
print(f"Multiplication :{c1 * c2}")
