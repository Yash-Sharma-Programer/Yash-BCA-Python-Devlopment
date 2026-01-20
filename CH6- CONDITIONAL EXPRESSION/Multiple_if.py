a = int(input("Enter your age\n"))

# if statement 1
if(a%2 == 0):
    print("a is even")

# End of if statement 1

# if statement no 2
if(a>=18):
    print("Your are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are enteing an invalid negative age ")


else:
    print("Your are below the age of consent")

# End of if statement no 2

print("End of Program")