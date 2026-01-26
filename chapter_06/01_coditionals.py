# if (condition1):
# #code
# elif (condition2): # this ladder will stop once a condition in an if or
# elif is met.
# #code
# elif(condition3):
# #code
# else:
# #code


no = int(input("Enter a number: "))

# if no > 100:
#     print("Mar ja bhai,\nAur kitna jiyega")
# elif no >= 18:
#     print("You can 'VOTE'")
# else:
#     print("You can't 'VOTE'")




if no < 100 and no >= 18:
    print("You can 'VOTE'")
#     print("Mar ja bhai,\nAur kitna jiyega")
# elif no >= 18:
#     print("You can 'VOTE'")
else:
    print("You can't 'VOTE'")
