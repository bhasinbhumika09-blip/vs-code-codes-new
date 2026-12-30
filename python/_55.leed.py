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
