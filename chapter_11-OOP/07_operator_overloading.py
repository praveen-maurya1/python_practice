class Number:
    def __init__(self, n):
        self.n = n
    
    def __add__(self, num):
        return self.n + num.n


n = Number(3)
m = Number(2)

# print(n.n+m.n)

print(f"{n+m}")

'''
__add__ special / magic method hai

Jab bhi + use hota hai, Python internally ye call karta hai

n + m

n.__add__(m)

Yahan:

self → n object

num → m object

'''