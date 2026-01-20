intervals = int(input("Enter no of intervals : "))
n = 1 
i = 1
while(n <= intervals):
    if(n == 1 or n ==intervals):
        print("*"*intervals)
    else:
        print("*", end="")
        print(" "*(intervals - 2), end="")
        print("*")
    n += 1    