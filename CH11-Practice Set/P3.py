class Employee:
    salary = 234
    increment = 20
    @property
    def salaryafterIncrement(self):
        return (self.salary + self.salary * (self.increment/100))

        @salaryafterIncrement.setter
        def salaryafterIncrement(self,salary):
            self.increment = ((salary/self.salary) - 1 )* 100


e = Employee()
# print(e.salaryafterIncrement)
e.salaryafterIncrement = 280
print(e.increment)