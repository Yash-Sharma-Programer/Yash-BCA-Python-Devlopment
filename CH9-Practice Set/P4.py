with open("Donkey.txt", "r") as f:
    line = f.read()
    line = line.replace("Donkey", " #####")
with open("Donkey.txt", "w") as f:
    f.write(line)
print("Replacement sucessfull!")