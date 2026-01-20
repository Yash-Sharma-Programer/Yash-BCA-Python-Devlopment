with open("Mine.txt") as f:
    content1 = f.read()
with open("Log.txt") as f2:
    content2 = f2.read()
if (content1 in content2):
    print("True")
else :
    print("False")