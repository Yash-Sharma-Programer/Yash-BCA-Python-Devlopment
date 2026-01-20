intervals = int(input("Enter no of intervals : "))
n = 1
i = 1 
s = "*"
while(n <= intervals):
    if(n == 1):
        print(s)
        i += 1
    else:
        print(s * i)
        i += 1
    n += 1
