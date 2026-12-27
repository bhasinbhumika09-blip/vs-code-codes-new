class clas:
    def __init__(self,name):
        self.name=name
        print(f"the name is {name}")
s1=clas("bhumika")
print(s1.name)

del s1
print(s1)    #error aayga bcz s1 ab exist nhi krta h