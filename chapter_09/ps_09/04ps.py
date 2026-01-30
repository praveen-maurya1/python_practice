# A file contains a word “Donkey” multiple times. You need to write a program
# which replace this word with ##### by updating the same file. 

# import re

with open("rough.txt","r") as f:
    # content = f.read()
    content = f.read().lower()

if "donkey" in content:
    content=content.replace("donkey","#####")
    # content = re.sub("donkey", "#####", content, flags=re.IGNORECASE)
    with open("rough.txt","w") as f:
        f.write(content) 
