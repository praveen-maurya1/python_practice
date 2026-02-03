list = [2, 3, 4, 5, 6, 2]

# COMPREHENSION

SquareList1 = [i * i for i in list] #list ko square krke aquareList me save kar rha hai
SquareList2 = [i * i for i in list if i<5] #list ko square krke aquareList me save kar rha hai with condition

print(SquareList1)
print(SquareList2)
