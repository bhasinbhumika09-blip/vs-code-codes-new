# Given an integer x, return true if x is a palindrome, and false otherwise.
# Example 1:
# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.


x=121
a=str(x)
n=len(a)
i=0
arr=[]
b="true"
for i in range (0,n):
    if(a[i]==a[n-i-1]):
        b="true"
        arr.append(b)

    else:
        b="flase"
        arr.append(b)

print(arr)
