class employee():
    lang="python"
    salary=1200000

    #function
    def getinfo(self):
        print(f"the language is {self.lang} and salary is {self.salary}")

bhumika=employee()
print(bhumika.lang,bhumika.salary)

bhumika.getinfo()