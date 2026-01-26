# Write a program to fill in a letter template given below with name and date.
# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''
from datetime import date
name=input("Enter your pyara sa name sir/mam: ")
Date=date.today()
print(f'''
Dear {name},
You are selected!
{Date}
''')

#Second and easy method

letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''

print(letter.replace("<|Name|>","Praveen").replace("<|Date|>","2026-01-24"))

