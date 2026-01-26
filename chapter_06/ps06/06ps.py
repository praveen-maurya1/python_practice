# Write a program to calculate the grade of a student from his marks from the
# following scheme:
# 90 – 100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 =>C
# 50 – 60 => D
# <50 => F


percent = int(input("Enter your percent : "))

if percent < 100 and percent >= 90:
    print("Your grade is EX")
elif percent < 90 and percent >= 80:
    print("Your grade is A")
elif percent < 80 and percent >= 70:
    print("Your grade is B")
elif percent < 70 and percent >= 60:
    print("Your grade is C")
elif percent < 60 and percent >= 50:
    print("Your grade is D")
else:
    print("Your are FAIL!")
