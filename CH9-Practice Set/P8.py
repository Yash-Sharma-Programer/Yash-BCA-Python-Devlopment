with open("text.txt") as f:
    line = f.read()
with open("Copy.txt", "w") as f:
    f.write(line)
print("Copy Sucessfully!")