class Complex_no : 
    iota = "i"
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        return self.n + num.n

    def __mul__(self, num):
        return self.n * num.n
    

n = Complex_no(5)
n1 = Complex_no(6)
c = n + n1
print(str(c) + "i")
d = n * n1

print(str(d) + "(i)^2")