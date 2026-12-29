# There are n kids with candies. You are given an integer array candies, where each candies[i] represents the number of candies the ith kid has, and an integer extraCandies, denoting the number of extra candies that you have.
# Return a boolean array result of length n, where result[i] is true if, after giving the ith kid all the extraCandies, they will have the greatest number of candies among all the kids, or false otherwise.
# Note that multiple kids can have the greatest number of candies.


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
            h.append(t)
            pass
        if(arr[j]<candies[i]):
            h.append(f)
            

print(candies)
print(arr)

print(h) 

# [true,false,false,false,false] 