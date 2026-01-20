try:
    a = int(input("Enter a no: "))
    b = int(input("Enter a no: "))
    print(a / b)

except ZeroDivisionError as v:
    print("Infinite")

