# multiple inheritance

class bhumi():
    self.name=name
    def show(self):
        print(f"the name is {name}")

class rashi():
    self.companyy=companyy
    def company(self):
        print(f"the company is {companyy}")

class child(bhumika,bhumi):
    self.salary=salary
    def salarry(self):
        print(f"the salary is {salary}")


emp=child("Bhumika","Microsoft",1200000)

emp.show()
emp.company()
emp.salary()
