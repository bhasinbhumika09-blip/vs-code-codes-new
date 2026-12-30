digits = [9,9,9,9]
# digits = [9]
n=len(digits)
carry=0
if(digits[n-1]!=9):
    digits[n-1]=digits[n-1]+1+carry
    carry=0
   

else:
    for i in range (n-1,-2,-1):
        if(digits[i]==9):
            digits[i]=digits[i]+1+carry

        if (digits[i]==10):
            carry=1
            digits[i]=0
            


print(digits)
