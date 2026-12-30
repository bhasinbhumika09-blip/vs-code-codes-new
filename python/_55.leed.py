# You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading 0's.
# Increment the large integer by one and return the resulting array of digits.

digits = [9,9,9,9]
# digits = [4,3,2,1]
# digits = [1,2,3]
# digits = [9]
n=len(digits)

def fun(digits):
    if(digits[n-1]!=9):
        digits[n-1]=digits[n-1]+1
   

    else:
        if(digits[n-1]==9):
            digits[n-1]=0
            for i in range (n,-1):
                digits[n-2]=digits[n-2]+1
                
            print(digits)

fun(digits)
print(digits)
