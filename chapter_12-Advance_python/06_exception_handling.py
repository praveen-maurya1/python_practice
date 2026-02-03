try:
    a = int(input("Enter a number please : "))
    print(a)
except ValueError as v:
    print(v)
    print("Please enter a valid value..")
except TypeError as t:
    print(t)
    print("Please enter a valid value..")
# except Exception as e:
#     print(e)
except:
    print("Error aa gya re baba!!")

    
print("Good you know the exception handling in python")
