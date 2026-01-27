
'''

  *
 ***
*****

'''

# rows = int(input("Enter a number: "))
# for i in range(1, rows + 1):
#     # print spaces
#     for j in range(rows - i):
#         print(" ", end="")

#     # print stars
#     for k in range(2 * i - 1):
#         print("*", end="")

#     print()

n = int(input("Enter a number: "))
for i in range(1,n+1):
    print(" "*(n-i), end="")
    print("*"*(2*i-1),end="")
    print("")

