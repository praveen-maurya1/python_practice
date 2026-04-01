friends = ["RAJU", "oranges", 5, 467.56, False, "Rastoogi"]
ramesh = [5, 8, 9, 6, 3, 7, 8, 7]

print(friends)

friends.append("rani sahiba")
print(friends)

ramesh.sort()
print(ramesh)

friends.reverse()
print(friends)

friends.insert(4, 99)  # index 4 pe 99 add kar dega
print(friends)


friends.remove("oranges")
print(friends)


a = friends.pop(3)
print(a)
print(friends)
