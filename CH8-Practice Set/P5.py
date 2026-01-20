# Method 1 
# def pattern(n):
#     for i in range(n , 0, -1):
#         print("*"*i)
# n = int(input("Enter a number: "))
# pattern(n)

# Method 2 
def pattern(n):
    if(n == 0):
        return
    print("*"*n)
    pattern(n-1)
n = int(input("Enter a number: "))
pattern(n)