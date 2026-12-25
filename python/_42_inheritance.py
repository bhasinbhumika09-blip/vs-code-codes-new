# multiple inheritance

class bhumi():
    def __init__(self, name):
        self.name = name
    def show(self):
        print(f"the name is {self.name}")

class rashi():
    def __init__(self, company):
        self.company = company
    def company(self):
        print(f"the company is {self.companyy}")

class child(rashi,bhumi):
    def __init__(self,name,company, salary):
            self.salary = salary
    
    def salarry(self):
        print(f"the salary is {self.salary}")


emp=child("Bhumika","Microsoft",1200000)

emp.show()
emp.company()
emp.salary()





# # Multiple Inheritance

# class bhumi():

#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(f"The name is {self.name}")


# class rashi():

#     def __init__(self, company):
#         self.company = company

#     def show_company(self):
#         print(f"The company is {self.company}")


# class child(rashi, bhumi):

#     def __init__(self, name, company, salary):
#         bhumi.__init__(self, name)
#         rashi.__init__(self, company)
#         self.salary = salary

#     def salarry(self):
#         print(f"The salary is {self.salary}")


# emp = child("Bhumika", "Microsoft", 1200000)

# emp.show()
# emp.show_company()
# emp.salarry()
