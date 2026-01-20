with open("Mine.txt") as f:
    count = 0
    for line in f:

        if("python" in line.lower()):
            count+= 1
            print(f"python is present in Line No.{count}")