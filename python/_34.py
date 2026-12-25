# Given an array nums. We define a running sum of an array as runningSum[i] = sum(nums[0]…nums[i]).
# Return the running sum of nums.
# Example 1:
# Input: nums = [1,2,3,4]
# Output: [1,3,6,10]
# Explanation: Running sum is obtained as follows: [1, 1+2, 1+2+3, 1+2+3+4].

n=int(input("size of array:"))
arr=[]
for i in range (0,n):
    a=int(input("array elements:"))
    arr.append(a)

# arry=[]
# def sum(n):
#     for i in range (0,n):
#         if(n==0):
#             return 0
#         else:
#             b=arr[i]+sum(n-1)
#             arry.append(b)

# print(sum(n))
sum=0
arry=[]
i=0
while (i<n):
    sum=sum+arr[i]
    arry.append(sum)
    i+=1

for i in range (0,n):
    print(arry[i])
