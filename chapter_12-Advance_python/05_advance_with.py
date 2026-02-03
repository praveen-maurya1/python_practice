
# ek with statment ke pe multiple files pe kaam kar skte ho

with(open("file.txt") as f1, open("poem.txt") as f2):
    print(f1.read())
    print(f2.read())