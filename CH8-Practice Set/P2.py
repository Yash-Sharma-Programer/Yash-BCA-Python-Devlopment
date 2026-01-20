def fahrenheit(c):
    f = (c * 9 / 5) + 32
    return f

celsius = float(input("Enter temperature in Celsius: "))
Fahrenheit = fahrenheit(celsius)

print("Temperature in Fahrenheit:", round(Fahrenheit,2))
