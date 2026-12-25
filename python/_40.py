class calculator():
    def __init__(self,n):
        print("the calculator calculates:")

    def square(self):
        print(f"{self.n*self.n}")

    def cube(self):
        print(f"{self.n*self.n*self.n}")

    def squareroot(self):
            print(f"{self.n**0.5}")

a=calculator(4)
a.square()
a.cube()
a.squareroot()