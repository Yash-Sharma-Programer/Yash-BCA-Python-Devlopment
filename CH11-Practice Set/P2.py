class Animal :
    def __init__(self , name):
        self.name = name


class Pets(Animal):
    def __init__(self):
        return self.name

class Dog(Pets):
    def __init__(self, bark):
        self.bark = bark


a = Dog("Bark")
a.name = "Dog"
print(a.name, a.bark)