def cm(inches):
    cm = inches * 2.54
    return cm

inch = float(input("Enter value in inches: "))
result = cm(inch)

print("Value in centimeters:", result)
