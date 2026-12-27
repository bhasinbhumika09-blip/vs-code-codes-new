# Given an integer x, return true if x is a palindrome, and false otherwise.
# Example 1:
# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.





a=12323
c=str(a)
b=c[::-1]

n=len(c)
for i in range(0,n):
    if(c==b):
        print("true")
        break
    else:
        print("false")
        break