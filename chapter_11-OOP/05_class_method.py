class Employee:
    a=1

    @classmethod #ye instance attribbute ke hote hue bhi class attributes ko dikhata hai
    def show(cls):
        print(f"The class attribute of a is {cls.a}")


e=Employee()
e.a=56

e.show()