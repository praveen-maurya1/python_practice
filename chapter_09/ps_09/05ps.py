# Repeat program 4 for a list of such words to be censored.


words=["donkey","bad","gnda"]
with open("rough.txt","r") as f:
    content = f.read().lower()
for i in words:
    content=content.replace(i,"#"*len(i))
with open("rough.txt","w") as f:
    f.write(content) 
    
