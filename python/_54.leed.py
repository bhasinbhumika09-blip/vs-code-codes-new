# Given an array of integers nums, return the number of good pairs.
# A pair (i, j) is called good if nums[i] == nums[j] and i < j.
# Example 1:
# Input: nums = [1,2,3,1,1,3]
# Output: 4
# Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.
# Example 2:
# Input: nums = [1,1,1,1]
# Output: 6
# Explanation: Each pair in the array are good.


nums = [1,2,3,1,1,3]

a=0

for i in range (0,len(nums)-1):
    for j in range (1,len(nums)):
        if (nums[i] == nums[j] and i!=j and i<j):
            # print(i,j)
            a=a+1
            # continue

print(a)