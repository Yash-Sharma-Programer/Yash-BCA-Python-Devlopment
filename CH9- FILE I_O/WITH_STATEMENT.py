# f = open("File.txt")
# print(f.read())
# f.close()

# # The same can be written using with statement
# with open("File.txt") as f:
#     print(f.read())

# You dont have to close the file

with open("File.txt", "w+") as f:
    f.write("High Score")
    
