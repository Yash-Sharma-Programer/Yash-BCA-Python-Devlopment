# Create an empty dictionary. Allow 4 friends to enter their favorite language as
# value and use key as their names. Assume that the names are unique.
dic = {}  
for i in range(1,4):
    key = input("Enter your Name\n")
    value = input("Enter Your favorite Language\n")
    dic.update({key: value})
print(dic)
