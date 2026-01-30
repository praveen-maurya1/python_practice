# Write a program to generate multiplication tables from 2 to 20 and write it to the
# different files. Place these files in a folder for a 13 – year old.

# GOOD QUESTION


def multTable(i):
    tab = ""
    for j in range(1, 11):
        tab += f"{i} X {j} = {i*j}\n"
    with open(f"tables/mulTab_{i}.txt", "w") as f:
        f.write(tab)


for i in range(2, 21):
    multTable(i)
