# You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading 0's.
# Increment the large integer by one and return the resulting array of digits.

digits = [4,3,2,1]

n=len(digits)
d=[]
def fun(digits):
    for i in range (n,0):
        if (digits[n]!=9):
            digits[n]=digits[n]+1
            d.append(digits[n])

        else:
            digits[n]=0
            fun(n-1)
            d.append(digits[n])
            d.append(fun(n-1))

fun([4,3,2,1])
print(d)