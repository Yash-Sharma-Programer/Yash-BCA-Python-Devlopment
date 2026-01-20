li = []

for i in range(0, 4):
    a = int(input(f"Enter number {i+1}\n"))
    li.append(a)
largest = li[0]

for i in range(0, 3):
    if li[i] > largest :
        largest = li[i]
print("Largest number is :-", largest)