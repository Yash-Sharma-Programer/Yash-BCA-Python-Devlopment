class Vector:
    def __init__(self, values):
        self.values = values
        self.n = len(values)

    def __add__(self, other):
        if self.n != other.n:
            raise ValueError("Vectors must have same dimensions")
        result = [self.values[i] + other.values[i] for i in range(self.n)]
        return Vector(result)

    def __mul__(self, other):
        if self.n != other.n:
            raise ValueError("Vectors must have same dimensions")
        dot_product = sum(self.values[i] * other.values[i] for i in range(self.n))
        return dot_product

    def __str__(self):
        return f"Vector{tuple(self.values)}"



v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

print(v1 + v2)     # Vector addition
print(v1 * v2)     # Dot product
