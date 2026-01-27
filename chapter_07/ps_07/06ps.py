n = int(input("Enter a number: "))

fact = 1
# i = 1
# while i <= n:
#     fact *= i
#     i += 1
# print(f"Factorial of {n} is {fact}")


for i in range(n):
    fact *= i+1


print(f"Factorial of {n} is {fact}")
