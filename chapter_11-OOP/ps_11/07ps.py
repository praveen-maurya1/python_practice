#  Override the __len__() method on vector of problem 5 to display the dimension of the
# vector.


class Vector:
    def __init__(self,l):
        self.l=l
    def __len__(self): #By overriding the __len__() method, we can make the built-in len() function return the dimension of a vector object.
        return len(self.l)       
    
v=Vector([1,2,7,8,7,9])

print(f"Length of vector is : {len(v)}")

