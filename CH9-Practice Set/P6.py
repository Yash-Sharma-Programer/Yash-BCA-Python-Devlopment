with open("Mine.txt") as f:
    read = f.read()
    print(read)
    if("python" in read):
        print("True")
    else :
        print("False")