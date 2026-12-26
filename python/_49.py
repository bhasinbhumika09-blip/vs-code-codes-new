# Given an integer x, return true if x is a palindrome, and false otherwise.
# Example 1:
# # Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.

a=int(input("Enter any number:"))

for i in range (0,len(str(a))):
    if(int(str(a[i]))==int(str(a[len(str(a))]-1)-int(str(a[i])+1))):
        print("true")

    else:
        print("false")