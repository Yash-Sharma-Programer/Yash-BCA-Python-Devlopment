try :
    with open("file1.txt", "r") as f:
        f.read()

except FileNotFoundError as v:
    print(v)

print("1")

try :
    with open("file2.txt", "r") as f:
        f.read()

except FileNotFoundError as v:
    print(v)



print(2)
try :
    with open("file3.txt", "r") as f:
        f.read()

except FileNotFoundError as v:
    print(v)


print(3)