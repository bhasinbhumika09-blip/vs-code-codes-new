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
for i in range(0,n-1):
    if(arr[i+1]>=candies[i]):
        h.append(t)
       
    else:
        h.append(f)
            

print(candies)
print(arr)

print(h) 

