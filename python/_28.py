a="python is easy language \nmyself bhumika \nAI&DS"
f=open("python/_29.txt","w")
f.write(a)
f.close()


f=open("python/_29.txt")
data=f.read()
print(data)
f.close()          #this same program can be performed using with statement like as below

with open("python/_29.txt") as f:
    print(f.read())

f=open("python/_29.txt")
d=f.readline()
print(d)
f.close()

f=open("python/_29.txt")
d1=f.readlines()
print(d1)
f.close()

print(type(d))
print(type(d1))