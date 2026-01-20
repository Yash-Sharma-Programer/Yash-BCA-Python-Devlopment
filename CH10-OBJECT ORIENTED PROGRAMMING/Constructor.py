class Employee :
    language = "Py" # This is an class attribute
    salary = 1200000
    def __init__(self, name, salary, language): # dunder methods which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good Morning")

yash = Employee("Yash", 1300000, "Java Script")
# yash.name = "Yash"
print(yash.name, yash.salary, yash.language)

# rohan = Employee()