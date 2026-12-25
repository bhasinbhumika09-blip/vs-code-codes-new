class bhumi():
    def __init__(self, name):
        self.name = name
    def show(self):
        print(f"the name is {self.name}")

class child(bhumi):
    def __init__(self,name, salary):
            self.name = name
            self.salary = salary
    
    def salarry(self):
        print(f"the salary is {self.salary}")

a=child("bhumika","300000")
a.show()
a.salarry()

                    