
f = open("file.txt")#by default reading mode me hi open hota hai
# data = f.read()
# data=f.readlines()
data=f.readline()
# ta=f.readline()
print(data)
# print(ta)
f.close()

#file ko read mode me kholta hai mtlb ki aap sirf pdh skte ho bss
f = open("file.txt","r")
data = f.read()
print(data)
f.close()

'''file ko write mode me kholta hai mtlb ki aap sirf likh skte ho bss
aur agr file bani nahi ho to ye file ban ke usme write kar dega
aur ye file ko rewrite krta hai mtlb agr pehle se file me kuchh likha hoga
to wo delete ho jayega pura '''

a="hey babu"
f = open("file.txt","w")
f.write(a)
f.close()

#ye file ke end me add krta hai
f = open("file.txt","a")
f.write("hey babu")
f.close()




