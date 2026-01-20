class Programmer :
    Company = "Microsoft"
    def __init__(self, name , salary, Experience):
        self.name = name
        self.salary = salary
        self.Experience = Experience


choice = 1
while(choice == 1):
    name = input("Enter your name: ")
    salary = int(input("Enter your salary: "))
    Experience = int(input("Enter Your Experience: "))
    employee_name = Programmer(name, salary, Experience)
    print(employee_name.name, employee_name.salary, employee_name.Experience)
    choice = int(input("Press 1 for continue: "))