# print third, fifth and seventh 

l = [1, 2, 3, 4, 5, 6 , 7]

for index, i in enumerate(l):
    if (index == 2 or index == 4 or index == 6):
        print(f"The Element at position {index + 1} is {i}")