# Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
# You must implement a solution with a linear runtime complexity and use only constant extra space.
# Example 1:
# Input: nums = [2,2,1]
# Output: 1

nums = [2,2,1]

n=len(nums)
for i in range (0,n-1):
    for j in range (1,n):
        if(nums[i]==nums[j]):
            continue
        else:
            if(nums[i]!=nums[j]):
                print(nums[i])
            