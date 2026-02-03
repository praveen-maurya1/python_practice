# try:
#     a = int(input("Enter a number please : "))
#     print(a)
# except Exception as e:
#     print(e)
# finally:
#     print("Hey tun finally block me ho ")
def func():
    try:
        a = int(input("Enter a number please : "))
        print(a)
        return
    except Exception as e:
        print(e)
        return
    finally: #agr finally na lgaye to function ke return hone ke baad kuchh bhi execute nahi hoga 
        print("Hey tun finally block me ho ")

func()

# finlaly chlta hi chlta hai aur iska use function me smjh aata hai 
# finally function ke return hone par bhi chlta hai mtlb return ko override kar deta hai