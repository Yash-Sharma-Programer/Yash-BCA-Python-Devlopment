class Employee:
    company = "ITC"
    def show(self):
        print(f"the name of the Company is {self.company}")

class coder:
    language = "Python"
    def printlanguages(self):
        print(f"Out of all the languages here is your language: {self.language}")

# class Programmer:
#     company = "ITC Infotech"
#     def show(self):
#         print(f"the name is {self.name} and the salary is {self.salary}")
        
#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.language}")

class Programmer(Employee, coder):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.language}")

a = Employee()
b = Programmer()

b.show()
b.printlanguages()
b.showLanguage()