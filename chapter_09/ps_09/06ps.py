# Write a program to mine a log file and find out whether it contains ‘python’

with open("rough.txt","r") as f:
    content = f.read().lower()
if "python" in content:
    print("yesssss!, python is present in  file")
else:
        print("noooooo!, python is not present in  file")