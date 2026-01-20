class Employee :
    language = "Py" # This is an class attribute
    salary = 1200000

    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good Morning")

yash = Employee()
yash.language = "Java Script" # This is an instance attribute
print(yash.language, yash.salary)
# Employee.getinfo(yash)
yash.getinfo()
yash.greet()
