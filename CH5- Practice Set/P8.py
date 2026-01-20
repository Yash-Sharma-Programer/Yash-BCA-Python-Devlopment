# If languages of two friends are same; what will happen to the program in problem
# 6?
dic = {}  
for i in range(1,4):
    key = input("Enter your Name\n")
    value = input("Enter Your favorite Language\n")
    dic.update({key: value})
print(dic)