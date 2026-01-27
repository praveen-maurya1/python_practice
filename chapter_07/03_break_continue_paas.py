# break statement--> loop ko break krne ke liye use hoti hain

# for i in range(100):
#     if i == 55:
#         break
#     print(i)


for i in range(0, 100, 2):
    if i == 54:
        break
    print(i)


# continue statement--> loop ki itreration ko skip krne ke liye use hoti hain

# for i in range(100):
#     if i == 55:
#         continue
#     print(i)


for i in range(0, 100, 5):
    if i == 55:
        continue
    print(i)


# paass--> for loop aadha likh ke agr hum us pr baad me kaam krna chahte hain to hum paas ka use krte hain taki apn aage ka code likh sake aur error na aaye

for i in range(100):
    pass


print("hello bhaiya ji")
