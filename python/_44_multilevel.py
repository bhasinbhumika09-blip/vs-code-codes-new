# multilevel inheritance


class bhumi():
    def __init__(self, name):
        self.name = name
    def show(self):
        print(f"the name is {self.name}")

class rashi(bhumi):
    def __init__(self, name,company):
        self.name = name
        self.company = company
    def com(self):
        print(f"the company is {self.company}")

class child(rashi):
    def __init__(self,name,company, salary):
            self.name = name
            self.company = company
            self.salary = salary
    
    def salarry(self):
        print(f"the salary is {self.salary}")

a=rashi()
a.name()
a.company()

print("\n")

b=child()
b.name()
b.salarry()
b.company()