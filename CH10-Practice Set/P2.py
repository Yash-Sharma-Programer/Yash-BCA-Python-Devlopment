import math
class Calculator :
    def __init__(self, Number):
        self.Number = Number
    def square(self):
        print(f"Square of {self.Number} is: {pow(self.Number, 2)}")
    def square_root(self):
        print(f"Square root of {self.Number} is: {math.sqrt(self.Number)}")
    def cube(self):
        print(f"Cube of {self.Number} is: {pow(self.Number, 3)}")

no = int(input("Enter number: "))
obj = Calculator(no)
choice = int(input("1 for Square, 2 for square root and 3 for cube: "))   
if(choice == 1):
    obj.square()
elif(choice == 2):
    obj.square_root()
elif(choice == 3):
    obj.cube()
else:
    print("Invalid choice")