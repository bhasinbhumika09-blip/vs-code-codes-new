# for loop 
for i in range (10):
    print(i)

print("\n")

for i in range (0,10,3):
    print(i)

print("\n")

# while loop
a=0
while a < 10:
    print(a)
    a += 1

print("\n")

# break statement: jo number denge vhi break hojayga aage nhi jayga
for b in range(10):
    if b == 5:
        break
    print(b)

print("\n")

# continue statement: jo number denge vhi skip hojayga aage jayga
for c in range(10):
    if c == 5:
        continue
    print(c)

# pass statement: maan lo maine aadha code likha nd mai uspe baad me kabhi kaam krungi toh pass ka use krte h
for d in range(10):
    if d == 5:
        pass
    else:
        print(d)