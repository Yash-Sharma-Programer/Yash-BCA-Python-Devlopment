name = input("Enter your name\n")
date = input("Enter date\n")

# letter = '''
# Dear Name,
# You are selected!
# Date
# '''
# repalce_letter = letter.replace("Name",name)
# repalce2_letter = repalce_letter.replace("Date", date)
# print(repalce2_letter)

# Method 2 
# input(f"Dear {name},\nYou are Selected!\n{date}")

#Method 3 

letter = '''
Dear Name,
You are selected!
Date
'''
print(letter.replace("Name", name).replace("Date", date))