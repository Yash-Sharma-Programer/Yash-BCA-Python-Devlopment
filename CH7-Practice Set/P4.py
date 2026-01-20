n = int(input("Enter number : "))
p_or_not = 0
if(n <= 1):
    print(f"{n} is Prime")
else :
    for i in range(2, n):
        if(n % i == 0):
            p_or_not = 1
            break
    if(p_or_not == 0):
        print(f"{n} is  a Prime Number")
    else:
        print(f"{n} is not a Prime Number")