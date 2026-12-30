digits = [9,9,9,9]
# digits = [9]
n=len(digits)
carry=0
if(digits[n-1]!=9):
    digits[n-1]=digits[n-1]+1
    carry=0
   

else:
    for i in range (n-1,-1,-1):
        if(digits[i]==9):
            digits[i]=digits[i]+1

        if (digits[i]==10):
            carry=1
            digits[i]=0

            n=n+1
            digits[-1]=0

print(digits)
