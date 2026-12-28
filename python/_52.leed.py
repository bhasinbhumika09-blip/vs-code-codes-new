# Given a non-negative integer x, return the square root of x rounded down to the nearest integer. The returned integer should be non-negative as well.
# You must not use any built-in exponent function or operator.
# For example, do not use pow(x, 0.5) in c++ or x ** 0.5 in python.



# a=4**(0.5)
x=8
i=0
for i in range (1,x):
    if(i*i==x):
        print("value of i is:",i)

    else:
        print("invalid")

# c=int(i)

# if (i==i and i==c):
#     print("square root is:",i)
# else:
#     print("round off to prev integer root is:",c)