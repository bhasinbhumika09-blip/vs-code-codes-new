digits = [8,9,9,9]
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

        elif(digits[i]!=9):
            carry=1
            digits[i]=digits[i]+carry

        else:
            carry=0
            break
    if carry==1:
        digits.insert(0,1)

    

          

print(digits)

