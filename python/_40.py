class calculator():
    def __init__(self,n):
        self.n=n
        print("the calculator calculates:")

    def square(self):
        print(f"{self.n*self.n}")

    def cube(self):
        print(f"{self.n*self.n*self.n}")

    def squareroot(self):
            print(f"{self.n**0.5}")
n=int(input("enter any number:"))
a=calculator(n)
a.square()
a.cube()
a.squareroot()