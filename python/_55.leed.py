digits = [9,9,9,9]
# digits = [4,3,2,1]
# digits = [1,2,3]
# digits = [9]
n=len(digits)
carry=0
# def fun(digits):
if(digits[n-1]!=9):
    digits[n-1]=digits[n-1]+1
    carry=0
   

else:
    # def fun (digits):
    for i in range (n-1,-1,-1):
        if(digits[i]==9):
            digits[i]=0
            carry=1
            digits[n-1-i]=digits[n-1-i]+carry
            
            

# fun(digits)
print(digits)
