class faltu:
    a = 1456
    @staticmethod
    def greet():
        print("Hello")

obj = faltu()
obj.a = 0
print(obj.a, obj.greet())