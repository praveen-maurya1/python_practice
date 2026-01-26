# Write a program to find out whether a given post is talking about “Harry” or not.
message=input("Enter your post : ")
p1="Harry"

if p1.lower() in message.lower():
    print("This post is talking about Harry")
else:
    print("This post is not talking about Harry")
