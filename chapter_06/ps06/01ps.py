no1 = int(input("Enter 1st number: "))
no2 = int(input("Enter 2nd number: "))
no3 = int(input("Enter 3rd number: "))
no4 = int(input("Enter 4th number: "))

# if no1 > no2:
#     if no1 > no3:
#         if no1 > no4:
#             print(no1, " is greatest")
#         else:
#             print(no4, " is greatest")
# elif no3 > no2:
#     if no3 > no4:
#         print(no3, " is grestest")
#     else:
#         print(no4, " is greatest")
# else:
#     print(no2," is greatest")


if no1 > no2 and no1 > no3 and no1>no4:
    print(no1, " is greatest")
elif no2 > no1 and no2 > no3 and no2>no4:
    print(no2," is greatest")
elif no3 > no1 and no3 > no2 and no3>no4:
    print(no3, " is grestest")
else:
    print(no4, " is greatest")