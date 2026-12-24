#printing star patterns

a=int(input("number:"))

for i in range (1,a+1):
    print(" "*(a-1))
    print("*"*(2*i-1),end="")



print("\n")
print("\n")
print("\n")


for i in range (1,a+1):
    if(i==1 or i==a):
        print("*"*(a),end="")

    else:
        print("*",end="")
        print(" "*(a-2),end="")
        print("*",end="")

    print(" ")