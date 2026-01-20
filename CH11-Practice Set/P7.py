class Vector:
    def __init__(self, values):
        self.values = values

    def __add__(self, other):
        return Vector([self.values[i] + other.values[i] 
                       for i in range(len(self.values))])

    def __mul__(self, other):
        return sum(self.values[i] * other.values[i] 
                   for i in range(len(self.values)))

    def __str__(self):
        return " + ".join(f"{self.values[i]}{chr(105+i)}"
                          for i in range(len(self.values)))

    def __len__(self):
        return len(self.values)



v = Vector([7, 8, 10])
print(v)          # 7i + 8j + 10k
print(len(v))     # Dimension of vector
