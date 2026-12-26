# Given an array nums of integers, return how many of them contain an even number of digits.
# Example 1:
# Input: nums = [12,345,2,6,7896]
# Output: 2
# Explanation: 
# 12 contains 2 digits (even number of digits). 
# 345 contains 3 digits (odd number of digits). 
# 2 contains 1 digit (odd number of digits). 
# 6 contains 1 digit (odd number of digits). 
# 7896 contains 4 digits (even number of digits). 
# Therefore only 12 and 7896 contain an even number of digits.

nums = [12,345,2,6,7896]
a=0
for i in range (0,len(nums)):
    for j in range (0,len(str(nums[i]))):
        if (int(str(nums[i][j])))%2==0:
            a=a+1
        else:
            print("not all digits are even")
print(a)
