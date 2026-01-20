# A spam comment is defined as a text containing following keywords:
# “Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
# to detect these spams.
# comment = '''
#    “Make a lot of money”, “buy now”, “subscribe this”, “click this”
# '''
# Method 1
# email = input("Enter your email\n")
# for word in comment:
#     if word in email:
#          print("Spam")
#          break
# else:
#     print("Not Spam")

# Method 2

comment = '''
    "make a lot of money",
    "buy now",
    "subscribe this",
    "click this"
'''

email = input("Enter your email:\n").lower()

if ("make a lot of money" in email or
    "buy now" in email or
    "subscribe this" in email or
    "click this" in email):
    print("Spam")
else:
    print("Not Spam")
