# Given an integer number n, return the difference between the product of its digits and the sum of its digits.
# Example 1:
# Input: n = 234
# Output: 15 
# Explanation: 
# Product of digits = 2 * 3 * 4 = 24 
# Sum of digits = 2 + 3 + 4 = 9 
# Result = 24 - 9 = 15


n=234
b=str(n)
s=0
p=1
i=0
for i in range (0,len(b)):
    p=p*(int(b[i]))
    s=s+(int(b[i]))

print("product of digits is:",p)
print("sum of digits is:",s)

print("result:",p-s)
