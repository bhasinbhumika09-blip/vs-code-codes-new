# Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.
# Example 1:
# Input: num = 38
# Output: 2
# Explanation: The process is
# 38 --> 3 + 8 --> 11
# 11 --> 1 + 1 --> 2 
# Since 2 has only one digit, return it.


num=38
b=0
c=[]
a=str(num)
for i in range (0,len(a)):
    b = int(a[i]) + b
    c.append(b)

print(c)