num = int(input("Enter numbers: "))
# Method 1
n = 1
i = 1
s = "*"

while n <= num:
    if n == 1  :
        print("  * ")
    elif(n == 2):
        print(f" {s * (i + 2)}")
        i += 2
        
        
       
         
    else:
        print(s * (i + 2))
        i += 2

    n += 1

# Method 2
# while n <= num:
#     spaces = num - n
#     stars = 2 * n - 1
#     print(" " * spaces + s * stars)
#     n += 1


# Method 3 
# for i in range(1, num + 1):
#     print(" "*(num - i), end="")
#     print(""((2 * i)-1), end="")
#     print("")
   
