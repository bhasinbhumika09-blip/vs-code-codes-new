# An array is monotonic if it is either monotone increasing or monotone decreasing.
# An array nums is monotone increasing if for all i <= j, nums[i] <= nums[j]. An array nums is monotone decreasing if for all i <= j, nums[i] >= nums[j].
# Given an integer array nums, return true if the given array is monotonic, or false otherwise.
# Example 1:
# Input: nums = [1,2,2,3]
# Output: true
# Example 2:
# Input: nums = [6,5,4,4]
# Output: true
# Example 3:
# Input: nums = [1,3,2]
# Output: false


nums = [1,3,2]
n=len(nums)

for i in range (0,n-1):
    for j in range (i+1,n):
        if (nums[i]>=nums[j] and nums[i]<=nums[j]):
            print(True)
            break

        # elif (nums[i]<=nums[j]):
        #     print(True)
        #     continue

        else:
            print(False)

