class Employee:
    a = 1

    @classmethod  # ye instance attribbute ke hote hue bhi class attributes ko dikhata hai
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

    """
        Python me @property ek decorator hai jo method ko variable ki tarah access karne deta hai.
        Matlab:
            Function likhoge
            Access variable ki tarah karoge
    """

    @property  # method ko read-only variable jaisa bana deta hai
    def name(self):
        return f"{self.fname} {self.lname}"

    @name.setter  # us variable ke through value set karne deta hai
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]


e = Employee()
e.a = 56

e.name = "Raju Rastoogi"
print(e.fname)
print(e.lname)

print(e.name)


# e.show()

"""
IMP NOTES-
pehle getter likhna hoga phir setter
pr dono chlte alg alg hain

Abstraction- mtlb hota hai ki implementation details chhupa dena maine se aur sirf necessary functionality dikhana

Encapsulation - data (variables) aur un par kaam karne wale methods ko ek hi unit (class) me band kar dena,
aur data ko direct access se protect karna.
"""
