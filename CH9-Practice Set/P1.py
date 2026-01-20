with open("p1.txt") as f:
    read = f.readline()
    if "twinkle" in read :
        print("Yes Present")
    else:
        print("Not present")