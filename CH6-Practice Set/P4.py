#  Write a program to find whether a given username contains less than 10
# characters or not.
name = input("Enter your name\n")
if(len(name)<10):
    print("Character is less than 10 character")
elif(len(name) == 10):
    print("Number of Character is equal to 10 character")
else:
    print("Character is grater than  10 character")