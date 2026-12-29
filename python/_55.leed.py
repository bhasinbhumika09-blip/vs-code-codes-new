# There are n kids with candies. You are given an integer array candies, where each candies[i] represents the number of candies the ith kid has, and an integer extraCandies, denoting the number of extra candies that you have.
# Return a boolean array result of length n, where result[i] is true if, after giving the ith kid all the extraCandies, they will have the greatest number of candies among all the kids, or false otherwise.
# Note that multiple kids can have the greatest number of candies.
# Example 1:
# Input: candies = [2,3,5,1,3], extraCandies = 3
# Output: [true,true,true,false,true] 
# Explanation: If you give all extraCandies to:
# - Kid 1, they will have 2 + 3 = 5 candies, which is the greatest among the kids.
# - Kid 2, they will have 3 + 3 = 6 candies, which is the greatest among the kids.
# - Kid 3, they will have 5 + 3 = 8 candies, which is the greatest among the kids.
# - Kid 4, they will have 1 + 3 = 4 candies, which is not the greatest among the kids.
# - Kid 5, they will have 3 + 3 = 6 candies, which is the greatest among the kids.

candies=[4,2,1,1,2]
n=len(candies)
extraCandies = 1
arr=[]
b=0
for i in range(0,n):
    b=candies[i]+extraCandies
    arr.append(b)

m=len(arr)
f=False
t=True
h=[]
for i in range(0,n):
    for j in range(0,m):
        if(arr[j]>=candies[i]):
            h.append(f)
            continue
        if(arr[i]!=c):
            h.append(t)

print(h) 


#  c=min(arr)
#         g=len(arr)
#         f=False
#         t=True
#         h=[]
#         for i in range (0,g):
#             if (arr[i]==c or arr[i]==c+1 or arr[i]==c+2):
#                 h.append(f)
#                 continue
#             if(arr[i]!=c):
#                 h.append(t)

#         return h