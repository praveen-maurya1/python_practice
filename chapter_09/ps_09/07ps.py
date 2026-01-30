# Write a program to find out the line number where python is present from ques 6.


with open("rough.txt", "r") as f:
    i = 1
    while True:
        content = f.readline()
        if content == "":
            print("file khali hai")
            break
        elif "python" in content:
            break
        i += 1

if "python" in content:
    print(f"yesssss!, python is present in  file\nat line no: {i}")
else:
    print(f"nooooooO!  python nahi hai re baba")

