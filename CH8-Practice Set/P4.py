def sum_n(n):
    if(n == 1):
        return 1
    return n + sum_n(n - 1)
n = int(input("Enter No of terms: "))

print(f"sum of first {n} number is: {sum_n(n)}")