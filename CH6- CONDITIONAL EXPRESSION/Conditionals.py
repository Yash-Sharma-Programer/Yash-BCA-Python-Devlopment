a = int(input("Enter your age:\n"))

# if elif else ladder

if(a>=18):
    print("Your are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are enteing an invalid negative age ")

elif(a==0):
    print("You are enteing 0 which is not a valid age")

else:
    print("Your are below the age of consent")