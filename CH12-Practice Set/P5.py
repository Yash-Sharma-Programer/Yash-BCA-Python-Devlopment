n = int(input("Enter a number: "))

table = [n * i for i in range(1, 11)]

with open("file1.txt", "w") as f :
    f.write(str(table))