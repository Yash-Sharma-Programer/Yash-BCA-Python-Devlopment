li = ["Yash", "Harsh", "Himanshu", "Manjit", "Anup"]
name = input("Enter the name you want to search in a list\n")
# if(li.index(name) == 0 or li.index(name)>0):
#     print(f"{name} is present in list")
# else:
#     print(f"{name} is not present in list")

if name in li:
    print(f"{name} is present in list")
else:
    print(f"{name} is not present in list")
