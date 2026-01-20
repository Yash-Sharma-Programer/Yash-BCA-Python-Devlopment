# Write a program to input eight numbers from the user and display all the unique
# numbers (once)

s = set()
for i in range(1,8):
    value = int(input("Enter the set value\n"))
    s.add(int(value))
print(s)