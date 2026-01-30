
#file clos krne ka headech khtm 
with open("file.txt") as f:
    print(f.read())



a="oom fum jharrate kaat rhi hai"

with open("file.txt", "w") as f:
    f.write(a)


with open("file.txt", "r") as f:
    text = f.read()
# Print the contents
print(text)