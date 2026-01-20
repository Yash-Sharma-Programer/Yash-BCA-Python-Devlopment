def mux(n):
    for i in range(1, 11):
        mux = n * i
        print(f"{n} X {i} is: {mux}")
n = int(input("Enter a no : "))
mux(n)
