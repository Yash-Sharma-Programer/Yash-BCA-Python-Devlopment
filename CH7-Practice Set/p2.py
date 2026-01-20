li = ["Harry", "Soham", "Sachin", "Rahul"]

# Method 1
# for i in range(0, 3):
#     if("S" in li[i]):
#         print(f"{li[i]}, Greet from Yash")

# Method 2
for name in li :
    if(name.startswith("S")):
        print(f"Hello, {name}")